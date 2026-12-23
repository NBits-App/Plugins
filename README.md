# NBits Plugins

Connect [NBNote](plugins/nbnote/) to a local AI agent. Ask it to explain a handwritten sketch, edit a diagram, or work on the selection in your open note.

## Set up with your agent

On the computer where NBNote is installed, copy this prompt into your agent's chat.

```text
Set up NBNote in my current client. Follow the instructions in
https://github.com/NBits-App/Plugins/blob/main/SETUP.md
Prefer the plugin. If unavailable, use local MCP or the skill with the CLI.
Verify the setup using help without opening or reading any notes.
```

This repository is private. If your agent cannot open the link, clone the repository with your GitHub account and point the agent to the local [SETUP.md](SETUP.md). Keep credentials out of chat.

```sh
git clone https://github.com/NBits-App/Plugins.git
cd Plugins
```

## Installation

Install NBNote with its command-line interface (`nbnote.exe` on Windows or `nbnote` on Linux). The plugin includes a [skill](plugins/nbnote/skills/nbnote/SKILL.md) and configuration to launch NBNote's built-in MCP server. The plugin does not install NBNote or its CLI.

Run `nbnote help mcp` in your client's environment. If it works, use the cloned repository as your marketplace directory. If the client cannot find the CLI, follow [Using a CLI outside PATH](#using-a-cli-outside-path) first. Choose one installation method per client.

### Codex and ChatGPT Desktop

From the marketplace directory, run the following commands with the Codex CLI.

```sh
codex plugin marketplace add .
codex plugin add nbnote@nbits
codex plugin list --marketplace nbits
```

If your Codex installation has access to the private repository, you can replace the first command with `codex plugin marketplace add NBits-App/Plugins` when the CLI is on PATH.

For ChatGPT Desktop using the same local Codex profile, restart the app if needed. Check for **NBits** and **NBNote** under **Plugins** and use a chat with local execution. If your client only supports local MCP, follow [Setup without a plugin](#setup-without-a-plugin).

### Claude Code

Run these commands from the marketplace directory.

```sh
claude plugin marketplace add ./
claude plugin install nbnote@nbits --scope user
claude plugin list
```

If Claude Code has access to the private repository and the CLI is on PATH, you can also install directly from the chat.

```text
/plugin marketplace add NBits-App/Plugins
/plugin install nbnote@nbits
```

### Antigravity

Install the plugin directory from the root of the marketplace.

```sh
agy plugin validate ./plugins/nbnote
agy plugin install ./plugins/nbnote
agy plugin list
```

Look for one skill and one MCP server, both named `nbnote`. The two files `mcp.json` and `mcp_config.json` support different versions of the plugin loader. No extra server registration is needed.

### Using a CLI outside PATH

From the cloned repository, use Python 3.9 or later to create a local marketplace. Replace the example path with the actual location of your NBNote CLI.

**Windows (PowerShell)**

```powershell
python tools/prepare.py --exe "C:\Program Files\NBNote\nbnote.exe" --output "$HOME\nbits-local"
cd "$HOME\nbits-local"
```

**Linux**

```sh
python3 tools/prepare.py --exe "/opt/nbnote/nbnote" --output "$HOME/nbits-local"
cd "$HOME/nbits-local"
```

Run your client's local installation commands from that directory. The portable plugin uses a Python launcher, so Python must be on the client's PATH. Otherwise, [register the MCP server directly](#local-mcp-server).

The script checks the MCP server and creates a copy containing your device's CLI path. Keep the copy private and in place while your client uses it. The script leaves PATH, client settings, and existing files unchanged. Omit `--output` to run only the server check.

## Setup without a plugin

### Local MCP server

For clients that support local stdio servers, register `nbnote` using the absolute path to the CLI and the single argument `mcp`. If your client uses `mcpServers`, merge the following example into your configuration, adjusting the path and preserving existing servers.

```json
{
  "mcpServers": {
    "nbnote": {
      "command": "C:\\Program Files\\NBNote\\nbnote.exe",
      "args": ["mcp"]
    }
  }
}
```

If the CLI is on PATH, you can use the appropriate command instead.

| Client | Command |
| --- | --- |
| Codex | `codex mcp add nbnote -- nbnote mcp` |
| Claude Code | `claude mcp add --scope user --transport stdio nbnote -- nbnote mcp` |
| Antigravity | `agy mcp add nbnote nbnote mcp` |

### Skill or terminal only

Copy the [nbnote skill directory](plugins/nbnote/skills/nbnote/) including `SKILL.md` into your client's personal skills directory. The skill needs shell access to the CLI or a configured MCP server. An agent without skill support can read the file as instructions and use the CLI directly.

## First use

1. Open a note in NBNote and select an area.
2. Start a new local chat and try this prompt.

   ```text
   What can you see in my current NBNote selection?
   ```

3. When the agent requests pairing, compare the code in the menu under the eye icon in the intended window. Approve the request if the codes match. You may need to pair again after a restart.

Review agent permissions in **Settings → General**. If file access is enabled, agents can also access closed notes without pairing with a window. The server runs locally, but your client may send requested text and images to its model provider. A web-only or cloud-only chat cannot reach your computer through this local installation.

## Updates and removal

- Set up the private marketplace separately on each device. To update a local clone, run `git pull --ff-only` in the original repository. If you generated a device-specific copy, create a new copy and point your client to it.
- Refresh the marketplace and reinstall the plugin if necessary. For a directly registered Git source, use `codex plugin marketplace upgrade nbits` or `claude plugin marketplace update nbits`.
- To uninstall, use `codex plugin remove nbnote@nbits`, `claude plugin uninstall nbnote@nbits`, or `agy plugin uninstall nbnote`. For manual installations, remove only the NBNote MCP entry or skill you added. End an active pairing from the eye menu in NBNote.

See the official guides for [Codex and ChatGPT](https://developers.openai.com/plugins/build/plugins/), [Claude Code](https://code.claude.com/docs/en/plugin-marketplaces), and [Antigravity](https://antigravity.google/docs/plugins/).
