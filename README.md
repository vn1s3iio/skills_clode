# skills_clode

## 复制技能名

点击代码框右上角即可复制名称。要安装指定技能，请跳到[完整提示词](#云端安装提示词)。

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

**安装学习笔记技能**

```text
请把 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到独立临时目录。
在该仓库根目录运行 python3 install_skill.py study-notes，仅安装 study-notes 到当前用户的真实主目录，不要更改 HOME。
核对 ~/.agents/skills/study-notes/ 下的SKILL.md。分别报告文件安装结果和 Codex 技能识别结果，无法验证时请注明原因。
不要执行技能任务、修改项目文件或环境配置，也不要上传或提交。
```

**安装文件夹同步技能**

```text
请把 https://github.com/vn1s3iio/skills_clode 的 main 分支克隆到独立临时目录。
在该仓库根目录运行 python3 install_skill.py sync-folders，仅安装 sync-folders 到当前用户的真实主目录，不要更改 HOME。
核对 ~/.agents/skills/sync-folders/ 下的SKILL.md、README.md 和 sync_folders.py。分别报告文件安装结果和 Codex 技能识别结果，无法验证时请注明原因。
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
