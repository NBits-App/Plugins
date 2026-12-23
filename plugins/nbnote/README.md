# NBNote

Use your local agent to explain handwriting, edit a selection, or draw a diagram. The plugin starts the installed NBNote CLI with `nbnote mcp`. The included skill guides the agent through working with the open note.

See the [installation guide](https://github.com/NBits-App/Plugins#installation) for supported clients and setup without a plugin. If Claude Code has GitHub access and the CLI is on PATH, you can install directly in chat.

```text
/plugin marketplace add NBits-App/Plugins
/plugin install nbnote@nbits
```

Open NBNote, select an area, and try this prompt.

```text
What does my NBNote selection say?
```

When pairing, verify the code in the eye menu of the intended window. Review agent permissions in **Settings → General**. Your client may send retrieved note contents and images to its model provider.
