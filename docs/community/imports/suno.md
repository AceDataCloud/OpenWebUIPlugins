# Suno by Ace Data Cloud

![Suno artwork](../../../_assets/community/suno.png)

Download the independent `suno.tool.json`. The Tool ID is `acedatacloud_suno`, with version `0.1.2` in GitHub v0.1.10. The SHA-256 is `70450f9c82fd331353e1e747fb456f2ee97d8acda3c215838828bc151ba2accd`. [Download](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.10/suno.tool.json) · [Native import steps](README.md)

Use a Suno task already owned by your application. Leave billing off. Use this prompt.

> Use Suno `retrieve_task` with `<my Suno task ID>`. Return the status and the audio result when available. Keep that ID for the next lookup.

The lookup uses `/suno/tasks`. Music and lyric generation remain separate actions for users who choose to turn billing on. [Exact author source](https://github.com/AceDataCloud/OpenWebUIPlugins/blob/03f54cd623bde259caa6d7c71420582034652fdb/tools/suno.py)
