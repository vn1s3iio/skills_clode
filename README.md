# skills_clode

个人 Codex 技能库。云端直接复制提示词，本机可按需安装。

| 技能 | 使用示例 |
| --- | --- |
| [study-notes](.agents/skills/study-notes/SKILL.md) | 把刚才的讨论整理成学习笔记，保留推导并更新目录。 |
| [sync-folders](.agents/skills/sync-folders/README.md) | 检查 GitHub 仓库最近一次上传，或在 Windows 本机设置定时同步。 |

## 云端免安装提示词

复制下面的提示词，只需把第一行的 `study-notes` 换成你想下载的技能名。

```text
帮我下载 study-notes 技能，供本次对话后续使用。
从 https://github.com/vn1s3iio/skills_clode 的 main 分支读取 .agents/skills/ 下对应的技能目录，将 SKILL.md 和同版本配套文件保存到独立临时目录。若下载的是 sync-folders，还需包含仓库根目录的 sync_folders.py。
只下载并核对文件，不安装、不执行技能、不修改项目或环境配置、不上传或提交。完成后告诉我技能名和保存路径，无法下载时说明原因。
```

下载后可在同一对话中按需使用。云端无法直接读取电脑上的 D 盘。

## 本机安装与更新

准备 Python 3.10+，[下载最新版 ZIP](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip) 并完整解压。

- **Windows** 双击 `Install-Skill.cmd`。定时上传还需要 Git for Windows。
- **macOS / Linux** 在仓库根目录运行 `python3 install_skill.py`。

重启 Codex 后输入 `$` 选择技能。更新时重复以上步骤，安装器会备份有变化的旧版本。

## 新增技能

在 `.agents/skills/<技能名>/` 下添加 `SKILL.md`，写明 `name`、`description` 和使用步骤，配套文件放在同一目录。推送到 `main` 后，云端可按需读取，本机重新安装即可。
