# Seedance by Ace Data Cloud

![Seedance artwork](../../../_assets/community/seedance.png)

Import `seedance.tool.json` as `acedatacloud_seedance`. Tool version `0.1.1`. SHA-256 `c39302f24214b17e6bdd297f2d671bb0b1f4a1d868bba3ee7ed0a2854ce8ed39`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/seedance.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/seedance/tasks` access. To look up an existing Seedance task, keep **Allow Billable Calls** off and ask:

> Use Seedance `retrieve_task` with `<my Seedance task ID>`. Show the status and the video link if ready. Use the same ID for any later lookup.

Text-to-video uses `generate_video` and `/seedance/videos`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/seedance.py)
