# skills_clode

## 建议优先安装

新环境先装 [skill-manager](.agents/skills/skill-manager/SKILL.md)，再用一句话安装、更新或恢复其他技能。将下面这段发给 Codex。

```text
请将 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到临时目录，在仓库根目录运行 python3 install_skill.py skill-manager。
只安装到当前用户的真实主目录，不改项目或环境配置，不执行技能任务。分别报告安装结果和 Codex 识别状态。
```

输入 `$` 查找技能。若菜单未刷新，在同一环境新开对话再试。

## 按需安装

**[学习笔记](.agents/skills/study-notes/SKILL.md)** · 整理推导和源码、复习自测、导出 HTML 或 PDF。

```text
$skill-manager 安装 study-notes
```

**[文件夹同步](.agents/skills/sync-folders/README.md)** · 在 Windows 上手动上传 D:\mydocuments 或持续监控更新，另支持定时上传。

```text
$skill-manager 安装 sync-folders
```

## 日常管理

每次发送一行。更新前自动备份，批量更新会跳过未安装的技能。

```text
$skill-manager 检查更新
$skill-manager 更新 study-notes
$skill-manager 更新全部已安装技能
$skill-manager 恢复 study-notes 上一个备份
```

<details>
<summary>复制技能名</summary>

```text
skill-manager
```

```text
study-notes
```

```text
sync-folders
```

</details>

<details>
<summary>跳过管理器，直接安装单个技能</summary>

```text
请将 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到临时目录，在仓库根目录运行 python3 install_skill.py study-notes。
只安装到当前用户的真实主目录，不改项目或环境配置，不执行技能任务。分别报告安装结果和 Codex 识别状态。
```

```text
请将 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到临时目录，在仓库根目录运行 python3 install_skill.py sync-folders。
只安装到当前用户的真实主目录，不改项目或环境配置，不执行技能任务。分别报告安装结果和 Codex 识别状态。
```

</details>

<details>
<summary>本机安装全部技能与新增技能</summary>

准备 Python 3.10+，[下载并解压仓库](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip)。Windows 双击 `Install-Skill.cmd`，macOS 或 Linux 在仓库根目录运行 `python3 install_skill.py`。管理器和文件夹同步还需要 Git。

新增技能时，把 `SKILL.md` 和配套文件放入 `.agents/skills/<技能名>/`，推送到 main 后即可按名称安装。

</details>
