# Fish Audio by Ace Data Cloud

![Fish Audio artwork](../../../_assets/community/fish_audio.png)

Import `fish_audio.tool.json` as `acedatacloud_fish_audio`. Tool version `0.1.1`. SHA-256 `d362b8caf5d6e0868ddc07ef7cc61a12237c5b85436523575b681736c743da83`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/fish_audio.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/fish/tasks` access. To look up an existing Fish Audio task, keep **Allow Billable Calls** off and ask:

> Use Fish Audio `retrieve_task` with `<my Fish Audio task ID>`. Show the status and the audio link if ready. Use the same ID for any later lookup.

Text-to-speech uses `text_to_speech` and `/fish/tts`. Select a saved voice ID or use the default voice. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/fish_audio.py)
