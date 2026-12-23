"""Verify NBNote over stdio and optionally prepare a device-local marketplace."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = Path("plugins/nbnote")
CONFIGS = (PLUGIN / "mcp.json", PLUGIN / "mcp_config.json",
           PLUGIN / ".claude-plugin/plugin.json")
FILES = (*CONFIGS, PLUGIN / "plugin.json", PLUGIN / "skills/nbnote/SKILL.md",
         PLUGIN / "README.md", Path(".agents/plugins/marketplace.json"),
         Path(".claude-plugin/marketplace.json"), Path("README.md"), Path("SETUP.md"))


def probe(executable):
    """No connection to a note, no pairing, no changes to any host configuration."""
    messages = [
        {"id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-11-25", "capabilities": {},
            "clientInfo": {"name": "nbits-setup", "version": "1"}}},
        {"method": "notifications/initialized"},
        {"id": 2, "method": "tools/list", "params": {}},
        {"id": 3, "method": "tools/call", "params": {
            "name": "nbnote", "arguments": {"args": ["help", "inspect"]}}},
    ]
    data = "".join(json.dumps(dict(jsonrpc="2.0", **m)) + "\n" for m in messages)
    result = subprocess.run([str(executable), "mcp"], input=data, capture_output=True,
                            encoding="utf-8", timeout=15, check=True)
    replies = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
    results = {r["id"]: r["result"] for r in replies if "id" in r}
    if results[1]["serverInfo"]["name"] != "nbnote":
        raise ValueError("Unerwarteter Server")
    if not any(t["name"] == "nbnote" for t in results[2]["tools"]):
        raise ValueError("Werkzeug nbnote fehlt")
    if results[3].get("isError") or not any(
        "inspect" in part.get("text", "") for part in results[3]["content"]
    ):
        raise ValueError("NBNote-Hilfe nicht abrufbar")


def local_server(files, executable):
    # Portable manifests allow only a name on PATH or a program inside the
    # package. Keep the executable in place beside its installation resources.
    interpreter = next((name for name in ("python3", "python")
                        if shutil.which(name)
                        and Path(shutil.which(name)).resolve() == Path(sys.executable).resolve()), None)
    if not interpreter:
        interpreter = "python" if sys.platform == "win32" else "python3"
        if not shutil.which(interpreter):
            raise ValueError("Python nicht im PATH. Stattdessen direkt MCP einrichten.")
    launcher = (
        "import os, subprocess, sys\n"
        f"command = [{str(executable)!r}, 'mcp']\n"
        "if sys.platform == 'win32':\n"
        "    sys.exit(subprocess.call(command))\n"
        "os.execv(command[0], command)\n"
    )
    files[PLUGIN / "launch.py"] = launcher.encode()
    return {"type": "stdio", "command": interpreter,
            "args": ["-I", "${PLUGIN_ROOT}/launch.py"]}


def prepare(executable, destination):
    files = {path: (ROOT / path).read_bytes() for path in FILES}
    for path in CONFIGS:
        config = json.loads(files[path])
        server = config["mcpServers"]["nbnote"]
        if server["args"] != ["mcp"]:
            raise ValueError(f"Unerwartete Startargumente in {path}")
        if path.name == "mcp.json":
            config["mcpServers"]["nbnote"] = local_server(files, executable)
        else:
            server["command"] = str(executable)
        files[path] = (json.dumps(config, indent=2, ensure_ascii=False) + "\n").encode()
    # Existing catalogs (including other plugins) are never overwritten.
    if destination.exists():
        if all((destination / p).is_file() and (destination / p).read_bytes() == data
               for p, data in files.items()):
            return
        raise ValueError("Ziel ist bereits belegt. Einen neuen Ordnernamen wählen.")
    destination.mkdir(parents=True)
    for path, data in files.items():
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", help="Vertrauenswürdige NBNote-CLI (Standard: nbnote im PATH)")
    parser.add_argument("--output", type=Path, help="Neuer lokaler Katalog, sonst nur prüfen")
    args = parser.parse_args()
    binary = args.exe or shutil.which("nbnote")
    if not binary:
        parser.error("NBNote fehlt im PATH. Mit --exe den vollständigen Pfad angeben.")
    executable = Path(binary).expanduser().resolve(strict=True)
    if executable.name.lower() not in ("nbnote.exe", "nbnote"):
        parser.error("Die CLI nbnote oder nbnote.exe angeben.")
    probe(executable)
    print("MCP OK: initialize, tools/list, nbnote help inspect")
    if args.output:
        destination = args.output.expanduser().resolve()
        prepare(executable, destination)
        print(f"Lokaler Katalog: {destination}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        sys.exit(f"Einrichtung fehlgeschlagen: {error}")
