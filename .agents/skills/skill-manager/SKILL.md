---
name: skill-manager
description: 管理 vn1s3iio/skills_clode 用户级技能。检查更新、安装单个技能、更新已安装技能或恢复上一个备份。仅在用户要求时操作。
---

# 技能管理

以当前用户真实主目录为准，不改 HOME，不在项目中写文件，不执行被管理技能的任务。仅管理本库在 ~/.agents/skills/ 下的同名目录。不要推送或修改 Windows 定时任务。

## 获取版本

使用 Git 和 Python 3.10+。每次操作在独立临时目录中浅克隆 https://github.com/vn1s3iio/skills_clode.git 的 main 分支，记录短提交号。检查 install_skill.py 的文件操作范围，再在该仓库根目录运行下表命令。Windows 用 py -3 替换 python3。不要运行当前项目中碰巧同名的程序。网络失败时报告原因，不用旧副本冒充最新版本。

## 按用户意图选择命令

| 请求 | 命令 |
| --- | --- |
| 列表、检查更新 | `python3 install_skill.py --check` |
| 安装指定技能 | `python3 install_skill.py study-notes` |
| 更新一个已安装技能 | `python3 install_skill.py --update study-notes` |
| 更新全部已安装技能（含本管理器） | `python3 install_skill.py --update` |
| 恢复指定技能上一个备份 | `python3 install_skill.py --restore study-notes` |

示例中的 study-notes 换成库内实际技能目录名。恢复时若目标不明确，先询问。不要省略参数运行安装器，除非明确要求安装库中所有技能。

- Current 表示与本次下载一致。Different 包括本地改动，不能断言一定是上游更新。Not installed 表示未安装，更新会跳过。
- 替换整个同名目录前自动备份到 ~/.agents/<技能名>-backups/时间戳/。恢复也会备份当前版本。检查请求只报告差异，不安装。失败时说明已完成的部分和出错的技能。
- 核对目标目录的 SKILL.md 和配套文件。更新后用同一提交的 --check 复核，恢复后与所选备份比对。报告提交号、处理结果及备份路径。区分文件安装与界面识别，必要时提示在同一环境重开对话。
