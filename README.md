# skills_clode

## 建议优先安装

| 技能 | 适合谁 | 安装提示词 |
| --- | --- | --- |
| [skill-manager](.agents/skills/skill-manager/SKILL.md) | **建议每个环境先装**，管理安装、检查更新和回滚 | [复制管理器提示词](#安装技能管理器) |
| [study-notes](.agents/skills/study-notes/SKILL.md) | 经常学习和复习，整理推导、代码、知识链接和自测题，按需导出 HTML 或 PDF | [复制笔记提示词](#安装学习笔记技能) |
| [sync-folders](.agents/skills/sync-folders/README.md) | 需要用 Windows 定时上传文件夹 | [复制同步提示词](#安装文件夹同步技能) |

### 安装技能管理器

复制到目标环境的新对话中。已有旧版学习笔记的用户，装好管理器后可直接说“更新 study-notes”。

```text
请把 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到独立临时目录。
在仓库根目录运行 python3 install_skill.py skill-manager，只安装技能管理器到当前用户的真实主目录，不更改 HOME。
检查 ~/.agents/skills/skill-manager/SKILL.md，分别报告文件安装和 Codex 识别结果。
不要执行其他技能任务、修改项目或环境配置、上传或提交。
```

### 日常管理

每次选一行发送。管理器按需获取 main 最新版本，需要 Git 和 Python 3.10+，不会在后台定时更新。

```text
$skill-manager 检查更新
$skill-manager 安装 study-notes
$skill-manager 更新 study-notes
$skill-manager 更新全部已安装技能
$skill-manager 恢复 study-notes 上一个备份
```

检查只比较文件。批量更新跳过未安装的技能，覆盖同名目录前会将旧版整体备份到 `~/.agents/<技能名>-backups/`。只管理当前环境中本库的同名用户级技能。Windows 已部署的同步任务需另行刷新。

## 复制技能名

点击代码框右上角即可复制名称。安装提示词见[推荐目录](#建议优先安装)。

**技能管理器**

```text
skill-manager
```

**[学习笔记](.agents/skills/study-notes/SKILL.md)**

```text
study-notes
```

**[文件夹同步](.agents/skills/sync-folders/README.md)**

```text
sync-folders
```

## 云端安装提示词

在目标环境的对话中发送对应提示词。每段只安装一个技能。

### 安装学习笔记技能

```text
请把 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到独立临时目录。
在该仓库根目录运行 python3 install_skill.py study-notes，仅安装 study-notes 到当前用户的真实主目录，不要更改 HOME。
核对 ~/.agents/skills/study-notes/ 下的 SKILL.md 和 export.md。分别报告文件安装结果和 Codex 技能识别结果，无法验证时请注明原因。
不要执行技能任务、修改项目文件或环境配置，也不要上传或提交。
```

### 安装文件夹同步技能

```text
请把 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到独立临时目录。
在该仓库根目录运行 python3 install_skill.py sync-folders，仅安装 sync-folders 到当前用户的真实主目录，不要更改 HOME。
核对 ~/.agents/skills/sync-folders/ 下的 SKILL.md、README.md 和 sync_folders.py。分别报告文件安装结果和 Codex 技能识别结果，无法验证时请注明原因。
不要执行技能任务、修改项目文件或环境配置，也不要上传或提交。
```

安装后输入 `$` 查找技能。如果菜单没有更新，可在同一环境新开对话再试。文件安装成功不代表当前界面已加载技能。云端无法直接读取电脑上的 D 盘。

## 本机安装与更新

准备 Python 3.10+，[下载最新版 ZIP](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip) 并完整解压。

- **Windows** 双击 `Install-Skill.cmd`。定时上传还需要 Git for Windows。
- **macOS / Linux** 在仓库根目录运行 `python3 install_skill.py`。

重启 Codex 后输入 `$` 选择技能。更新时重复以上步骤，安装器会备份有变化的旧版本。

## 新增技能

在 `.agents/skills/<技能名>/` 下添加 `SKILL.md`，写明 `name`、`description` 和使用步骤，配套文件放在同一目录。推送到 `main` 后，重新运行安装器即可获取新技能。
