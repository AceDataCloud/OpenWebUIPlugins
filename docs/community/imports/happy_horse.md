# HappyHorse by Ace Data Cloud

![HappyHorse artwork](../../../_assets/community/happy_horse.png)

Import `happy_horse.tool.json` as `acedatacloud_happy_horse`. Tool version `0.1.1`. SHA-256 `664712220ab902ebadf869e17308f6d58e6e290ac08d1e7b78bee6f331c0372f`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/happy_horse.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/happyhorse/tasks` access. To look up an existing HappyHorse task, keep **Allow Billable Calls** off and ask:

> Use HappyHorse `retrieve_task` with `<my HappyHorse task ID>`. Show the status and the video link if ready. Use the same ID for any later lookup.

Text-to-video uses `generate_video` and `/happyhorse/videos`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/happy_horse.py)
