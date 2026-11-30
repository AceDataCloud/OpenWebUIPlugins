# Import one Open WebUI Tool

Download the ToolForm for the service you use. Each ToolForm keeps its own Tool ID, private access, an empty masked application key, and billable calls off by default. Separate ZIPs include product artwork. [ACE Music, Suno and GPT Image v0.1.6](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/tag/v0.1.6) · [Search, image and video tools v0.1.7](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/tag/v0.1.7) · [Audio, image and video tools v0.1.8](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/tag/v0.1.8)

| Service | Import file | Product walkthrough |
| --- | --- | --- |
| ACE Music | [acemusic.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/acemusic.tool.json) | [ACE Music guide](acemusic.md) |
| Suno | [suno.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/suno.tool.json) | [Suno guide](suno.md) |
| GPT Image | [gpt_image.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/gpt_image.tool.json) | [GPT Image guide](gpt_image.md) |

| HappyHorse | [happy_horse.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/happy_horse.tool.json) | [HappyHorse guide](happy_horse.md) |
| Veo | [veo.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/veo.tool.json) | [Veo guide](veo.md) |
| Nano Banana | [nano_banana.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/nano_banana.tool.json) | [Nano Banana guide](nano_banana.md) |
| Seedance | [seedance.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/seedance.tool.json) | [Seedance guide](seedance.md) |
| Seedream | [seedream.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/seedream.tool.json) | [Seedream guide](seedream.md) |
| Wan | [wan.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/wan.tool.json) | [Wan guide](wan.md) |
| Google Search | [google_search.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/google_search.tool.json) | [Google Search guide](google_search.md) |

| Fish Audio | [fish_audio.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/fish_audio.tool.json) | [Fish Audio guide](fish_audio.md) |
| Flux | [flux.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/flux.tool.json) | [Flux guide](flux.md) |
| Grok | [grok.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/grok.tool.json) | [Grok guide](grok.md) |
| Kling | [kling.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/kling.tool.json) | [Kling guide](kling.md) |
| MiniMax H3 | [minimax_h3.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/minimax_h3.tool.json) | [MiniMax H3 guide](minimax_h3.md) |
| Qwen Image | [qwen_image.tool.json](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/qwen_image.tool.json) | [Qwen Image guide](qwen_image.md) |

## Native import

1. As an administrator, use **Workspace → Tools → Import** and select the downloaded JSON. Check the Tool ID and review its Python code before confirming. Update the existing item if the same ID is already installed.
2. Grant **Read** to the intended users and make that Tool available to the chat model. Each user enters their own application key in **User Valves**. Leave **Allow Billable Calls** off for a lookup.
3. Use your own existing task ID from the selected service and the prompt in the individual guide. Use the same ID for subsequent reads. For Google Search, follow its own instructions for a single intended search.
4. For Community sharing, use **Workspace → Tools → Share** on the exact imported Tool. Check the existing publisher listings and the artwork field with the authorized Community account. The downloads above are the GitHub author releases. [Community guide](https://docs.openwebui.com/features/extensibility/community)

## 中文导入说明

管理员进入 **Workspace → Tools → Import**，选上表对应 JSON，核对 Tool ID 和源码后保存。已有同一 ID 时更新原条目。给目标用户授予 **Read**，并在对应会话中选择该 Tool。每位用户在 **User Valves** 配置自己的应用 Key。仅查询时保持 **Allow Billable Calls** 关闭，输入同一服务原任务 ID。Google Search 同步返回结果，搜索前按专页说明开启计费。社区正式发布与 GitHub 导入分别验收。
