# NBits Plugins

Connect your AI agent to [NBNote](https://github.com/NBits-App/NBNote) to read handwriting, edit diagrams, and work with the selection in your open note.

## Installation

Paste this into your local agent’s chat.

```text
Install the NBNote plugin for this client using
https://github.com/NBits-App/Plugins/blob/main/SETUP.md
```

<details>
<summary>Manual installation for Claude Code, Codex, ChatGPT Desktop, and Antigravity</summary>

These commands require the `nbnote` CLI on your PATH.

**Claude Code** (in chat)

```text
/plugin install nbnote --marketplace NBits-App/Plugins
```

**Codex** (in a terminal)

```sh
codex plugin marketplace add NBits-App/Plugins
codex plugin add nbnote@nbits
```

For **ChatGPT Desktop** with the same local Codex profile, enable NBNote under **Plugins**.

**Antigravity** (in a terminal)

```sh
git clone https://github.com/NBits-App/Plugins.git
agy plugin install ./Plugins/plugins/nbnote
```

</details>

[Other clients and custom CLI paths](SETUP.md)

## Try it

Select a sketch or diagram in NBNote, then ask in a new local chat.

```text
Explain my selection in NBNote.
```

On first use, check the pairing code under the eye icon in the NBNote window you want to share. Approve only if the codes match.

Manage agent access in **Settings → General**. Your client may send note text and images to its model provider.
