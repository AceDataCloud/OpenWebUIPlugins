# ACE Music by Ace Data Cloud

![ACE Music artwork](../../../_assets/community/acemusic.png)

Download the independent `acemusic.tool.json`. The Tool ID is `acedatacloud_acemusic`, with version `0.1.1` in GitHub v0.1.6. The SHA-256 is `20c44624bce8954aa936d142bd89af562800bc61048a0b472c78c7904aae8f7f`. [Download](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/acemusic.tool.json) · [Native import steps](README.md)

For a task-only walkthrough, use an existing ACE Music task and an application key with `/acemusic/tasks` access. Leave billing off. Use this prompt.

> Use ACE Music `retrieve_task` with `<my ACE Music task ID>`. Show the returned status and use the same ID when I ask again.

Completed tasks show available output links. A partially failed result can still show completed tracks from the original task. The workflow retains its `/acemusic/audios` and `/acemusic/lyrics` actions behind the billing switch. [Exact author source](https://github.com/AceDataCloud/OpenWebUIPlugins/blob/03f54cd623bde259caa6d7c71420582034652fdb/tools/acemusic.py)
