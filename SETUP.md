# Set up NBNote in the current client

Follow these instructions when the user asks you to set up NBNote. Configure only the current client on this device unless the user asks for more.

## 1. Check the environment

- Identify your client and device from your runtime. Other installed apps may be unrelated. Ask if the target is unclear. Check the available tools, plugins, MCP servers, and skills. If NBNote already works, skip to step 4.
- You need local access to the computer running NBNote. If your cloud, browser, container, or SSH session lacks that access, explain what is missing. Do not expose a public service. In T3 Code, use the built-in server management tool for MCP changes.
- Use an existing trusted copy of `NBits-App/Plugins` or clone `https://github.com/NBits-App/Plugins.git` into a new permanent user directory with the existing Git credentials. Never request tokens in chat. Review the manifests and helper scripts before running them.
- Find the trusted CLI with `Get-Command nbnote -CommandType Application` or `command -v nbnote`. Also check alongside the installed app or in `target/release` and `target/debug` of an existing NBNote development checkout. Verify the executable's origin and run `nbnote help mcp`. Use the command-line executable. If missing, ask for its location or a version of NBNote that includes the CLI. Avoid unrelated packages with the same name.

## 2. Prefer the plugin

Use the client's plugin manager and the current user's profile. Preserve existing sources, settings, and permissions. Check for conflicts with the marketplace name `nbits` or the plugin and server name `nbnote` before making changes. Never overwrite unrelated entries, register duplicate servers, or manually edit plugin caches. Respect approval prompts, organization policies, and explicitly disabled integrations.

If the client can run `nbnote` from PATH, use the repository root as the marketplace. Otherwise, use Python 3.9 or later from the repository root to create a private copy outside the checkout.

```sh
python tools/prepare.py --exe "<absolute CLI path>" --output "<new permanent marketplace directory>"
```

Use `python3` if needed. The script checks MCP help and stores the CLI path in the local copy. Keep that copy private. The portable plugin uses Python to launch the CLI. If Python is unavailable on the client's PATH, use step 3 with the absolute CLI path.

Replace `<marketplace>` below with the absolute path to the selected directory. Check the syntax against your client's built-in help.

| Current client | Installation |
| --- | --- |
| Codex or ChatGPT Desktop with a local Codex profile | Run `codex plugin marketplace add "<marketplace>"`, then `codex plugin add nbnote@nbits`. Enable NBNote under **Plugins** in ChatGPT Desktop if needed. |
| Claude Code | Run `claude plugin marketplace add "<marketplace>"`, then `claude plugin install nbnote@nbits --scope user`. |
| Antigravity | Run `agy plugin validate "<marketplace>/plugins/nbnote"`, then `agy plugin install "<marketplace>/plugins/nbnote"`. |
| Other clients | If the client supports the Agent Plugins format, use its documented import process for `<marketplace>/plugins/nbnote`. Otherwise, continue to step 3. |

Skip steps already completed for the correct source. Investigate existing installation conflicts. If activation requires approval or a restart, report that requirement and avoid installing a second integration.

## 3. Set up without a plugin

Choose the first supported option.

- **Local MCP** — Use the client's supported mechanism to register a stdio server named `nbnote`. Set the command to the absolute path of the trusted CLI and the argument list to `["mcp"]`. No URL, API key, or extra environment variables are required. See the [examples](README.md#local-mcp-server). If the client supports standalone skills, add the skill below only if missing.
- **Skills and shell** — Copy `plugins/nbnote/skills/nbnote` to the client's personal skills directory so the resulting file is `nbnote/SKILL.md`. If the CLI is outside PATH, record its absolute path for local calls only in this installed copy. Verify that the client detects the skill.
- **Shell only** — Read the skill for this session and call the CLI by its absolute path. Explain that this setup does not persist.
- **No local execution** — Explain which capability is missing. Instructions alone cannot control the app.

## 4. Verify the result

1. Check the client's plugin, MCP, or skill list. For MCP, find the `nbnote` tool and call it with `{"args":["help","inspect"]}`. For CLI-only access, run `nbnote help inspect`. You can separately test the server with `python tools/prepare.py --exe "<CLI path>"`. This alone does not verify the connection from the client.
2. Never open, read, or edit notes, grant permissions, or pair a session to test installation. For the first real request involving an open note, have the user confirm the pairing code in the eye menu of the intended window.
3. Report the client, installation method, changed locations, and checks that passed. Distinguish installation, loading in the client, and pairing with a note. Mention any required restart, new chat, or confirmation. If setup fails, clean up only incomplete entries you created and can identify reliably.
