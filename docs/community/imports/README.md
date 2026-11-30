# Import ACE Music, Suno, and GPT Image separately

Choose one service and download its own ToolForm. All three ToolForms were independently loaded by Open WebUI 0.13.5 before release. The v0.1.6 release also provides individual ZIPs with product artwork. Import retained the original Tool ID and defaulted to private access, an empty masked API key, and billable calls off. [Published release](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/tag/v0.1.6) · [Native host acceptance](https://github.com/AceDataCloud/OpenWebUIPlugins/actions/runs/46314307791)

| Service | Import file | Original task lookup |
| --- | --- | --- |
| ACE Music | [acemusic.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/acemusic.tool.json) | [ACE Music guide](acemusic.md) |
| Suno | [suno.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/suno.tool.json) | [Suno guide](suno.md) |
| GPT Image | [gpt_image.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/gpt_image.tool.json) | [GPT Image guide](gpt_image.md) |

## Native import

1. As an administrator, use **Workspace → Tools → Import** and select the downloaded JSON. Check the Tool ID and review its Python code before confirming. Update the existing item if the same ID is already installed.
2. Grant **Read** to the intended users and make that Tool available to the chat model. Each user enters their own application key in **User Valves**. Leave **Allow Billable Calls** off for a lookup.
3. Use your own existing task ID from the selected service and the prompt in the individual guide. Use the same ID for subsequent reads.
4. For Community sharing, use **Workspace → Tools → Share** on the exact imported Tool. Check the existing publisher listings and the artwork field with the authorized Community account. The downloads above are the GitHub author releases. [Community guide](https://docs.openwebui.com/features/extensibility/community)

## 中文导入说明

管理员进入 **Workspace → Tools → Import**，选上表对应 JSON，核对 Tool ID 和源码后保存。已有同一 ID 时更新原条目。给目标用户授予 **Read**，并在对应会话中选择该 Tool。每位用户在 **User Valves** 配置自己的应用 Key。仅查询时保持 **Allow Billable Calls** 关闭，输入同一服务原任务 ID。社区正式发布与 GitHub 导入分别验收。
