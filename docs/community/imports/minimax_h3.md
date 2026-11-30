# MiniMax H3 by Ace Data Cloud

![MiniMax H3 artwork](../../../_assets/community/minimax_h3.png)

Import `minimax_h3.tool.json` as `acedatacloud_minimax_h3`. Tool version `0.1.1`. SHA-256 `6c8a8da1dcd308c1141de644506b11328d61eed42d4a37613c9a2a1294d07a05`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/minimax_h3.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/minimax/tasks` access. To look up an existing MiniMax H3 task, keep **Allow Billable Calls** off and ask:

> Use MiniMax H3 `retrieve_task` with `<my MiniMax H3 task ID>`. Show the status and the video link if ready. Use the same ID for any later lookup.

The `generate_video` action submits text-to-video to `/minimax/videos` using MiniMax H3. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/minimax_h3.py)
