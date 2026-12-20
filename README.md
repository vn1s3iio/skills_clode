# skills_clode

个人 Codex 技能库。云端直接复制提示词，本机可按需安装。

| 技能 | 使用示例 |
| --- | --- |
| [study-notes](.agents/skills/study-notes/SKILL.md) | 把刚才的讨论整理成学习笔记，保留推导并更新目录。 |
| [sync-folders](.agents/skills/sync-folders/README.md) | 检查 GitHub 仓库最近一次上传，或在 Windows 本机设置定时同步。 |

## 云端免安装提示词

在能访问 GitHub 的新对话中粘贴下面整段，按需替换最后一行。

```text
请在本次对话中按需使用 https://github.com/vn1s3iio/skills_clode 的 main 分支。
从 .agents/skills/ 下各目录的 SKILL.md 选择匹配的技能，优先使用我指定的技能。
读完对应说明后，在当前项目中完成任务。需要时读取同版本的配套文件，sync_folders.py 位于仓库根目录。
不要安装技能或修改环境配置。仅查询时不要改动项目或上传文件。无法访问时请说明原因。
任务：列出可用技能，每个给一个中文使用示例。
```

同一对话里可以直接说「用 study-notes 整理今天的笔记」。云端无法直接读取电脑上的 D 盘。

## 本机安装与更新

准备 Python 3.10+，[下载最新版 ZIP](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip) 并完整解压。

- **Windows** 双击 `Install-Skill.cmd`。定时上传还需要 Git for Windows。
- **macOS / Linux** 在仓库根目录运行 `python3 install_skill.py`。

重启 Codex 后输入 `$` 选择技能。更新时重复以上步骤，安装器会备份有变化的旧版本。

## 新增技能

在 `.agents/skills/<技能名>/` 下添加 `SKILL.md`，写明 `name`、`description` 和使用步骤，配套文件放在同一目录。推送到 `main` 后，云端可按需读取，本机重新安装即可。
