# Install the NBNote plugin

Configure the current client on this device. Leave the NBNote application and its permissions unchanged. Prefer the native plugin. If the client cannot load it, use [local MCP or a skill](#other-clients).

## Check the environment

1. Identify the active client from your runtime. Check its tools, plugins, MCP servers, and skills. If the integration already works, skip to [verification](#verify-the-installation).
2. Confirm you can run commands on the computer with NBNote. A cloud-only chat needs a local execution option. If none exists, explain the limitation and stop. Never expose a public server.
3. Locate the trusted NBNote CLI with `Get-Command nbnote -CommandType Application` or `command -v nbnote`. Also check alongside the app or in an existing development checkout under `target/release` or `target/debug`. Verify its origin and run `nbnote help mcp`. If missing, ask for the CLI location. Do not install NBNote or a similarly named package.

Use the current user's profile. Keep existing sources, settings, and permissions. Check for conflicts with `nbits` and `nbnote`. Skip completed steps, avoid duplicate servers, and respect approvals and disabled integrations. If a restart or confirmation is pending, report it instead of installing another integration.

## Install the plugin

When the CLI is on the client's PATH, use the commands for the active client. Check the installed version's help if necessary.

**Claude Code**

```sh
claude plugin install nbnote --marketplace NBits-App/Plugins
```

**Codex and ChatGPT Desktop with a shared local Codex profile**

```sh
codex plugin marketplace add NBits-App/Plugins
codex plugin add nbnote@nbits
```

In ChatGPT Desktop, enable NBNote under **Plugins** if needed. Use a chat with local execution.

**Antigravity and other Agent Plugins clients**

Use a [local copy](#local-copy) and import `plugins/nbnote` with the client's plugin manager. In Antigravity, run the following from the repository root.

```sh
agy plugin validate ./plugins/nbnote
agy plugin install ./plugins/nbnote
```

## Local copy

Reuse a trusted checkout or clone the repository into a permanent user directory. Review the manifests and helper scripts before running them.

```sh
git clone https://github.com/NBits-App/Plugins.git
cd Plugins
```

### Custom CLI path

If the CLI is outside the client’s PATH, use Python 3.9 or later from the repository root. Choose a new directory outside the checkout and substitute absolute paths below.

```sh
python tools/prepare.py --exe "<CLI path>" --output "<new local marketplace directory>"
```

Use `python3` if needed. The helper checks the server and writes a device-specific copy outside the checkout. Keep this copy on the device while it is in use. If the client cannot run Python, [configure MCP directly](#other-clients) with the absolute CLI path.

Use the generated directory as the source for installation. For Claude Code or Codex, replace `NBits-App/Plugins` in the command above with the quoted absolute directory path. For Antigravity, run its commands from that directory.

## Other clients

Use the first option supported by the client.

- **Local MCP** — Register a stdio server named `nbnote` with the absolute CLI path as the executable and `["mcp"]` as its arguments. Use the client's server manager, including in T3 Code. No URL or API key is needed. Add the skill below if supported and missing.
- **Skills and shell** — Copy the [nbnote skill directory](plugins/nbnote/skills/nbnote/) into the client's personal skills directory as `nbnote/SKILL.md`. If needed, add the absolute CLI path to that installed copy only.
- **Shell only** — Read the [skill](plugins/nbnote/skills/nbnote/SKILL.md) and use the CLI directly. Tell the user this applies only to the current session.

## Verify the installation

Check the client's plugin, MCP, or skill list. Call the `nbnote` tool with `{"args":["help","inspect"]}` or run `nbnote help inspect` for CLI-only access. The optional command `python tools/prepare.py --exe "<CLI path>"` checks the server separately. It cannot confirm that the client loaded it.

Do not open, read, or edit notes, change permissions, or pair a window during setup. On the first real request, ask the user to approve the request in the intended NBNote window. Reuse that pairing for the session.

Report what was installed, what the client loaded, and any remaining action. Clean up only incomplete entries you created.

## Update or remove

- For GitHub sources, refresh with `codex plugin marketplace upgrade nbits` or `claude plugin marketplace update nbits`. For a local clone, run `git pull --ff-only`. Regenerate device-specific copies in a fresh directory, update the source, and reinstall if needed.
- Remove with `codex plugin remove nbnote@nbits`, `claude plugin uninstall nbnote@nbits`, or `agy plugin uninstall nbnote`. For a manual setup, remove only the NBNote server or skill you added. End an active pairing in NBNote's eye menu.
