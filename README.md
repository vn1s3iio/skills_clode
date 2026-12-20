# skills_clode

## 复制技能名

点击代码框右上角即可复制名称。要直接下载，请跳到[完整提示词](#云端免安装提示词)。

**[学习笔记](.agents/skills/study-notes/SKILL.md)**

```text
study-notes
```

**[文件夹同步](.agents/skills/sync-folders/README.md)**

```text
sync-folders
```

## 云端免安装提示词

选一段复制到新对话即可，无需替换技能名。

**下载学习笔记技能**

```text
帮我下载 study-notes 技能，供本次对话后续使用。
从 https://github.com/vn1s3iio/skills_clode 的 main 分支下载 .agents/skills/study-notes/ 到独立临时目录。
只下载并核对 SKILL.md 和配套文件，不安装、不执行、不修改项目或环境配置、不上传或提交。成功后告诉我技能名和保存路径，失败时说明原因。
```

**下载文件夹同步技能**

```text
帮我下载 sync-folders 技能，供本次对话后续使用。
从 https://github.com/vn1s3iio/skills_clode 的 main 分支下载 .agents/skills/sync-folders/ 和同版本的根目录脚本 sync_folders.py 到独立临时目录。
只下载并核对 SKILL.md 和配套文件，不安装、不执行、不修改项目或环境配置、不上传或提交。成功后告诉我技能名和保存路径，失败时说明原因。
```

下载后可在同一对话中按需使用。云端无法直接读取电脑上的 D 盘。

## 本机安装与更新

准备 Python 3.10+，[下载最新版 ZIP](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip) 并完整解压。

- **Windows** 双击 `Install-Skill.cmd`。定时上传还需要 Git for Windows。
- **macOS / Linux** 在仓库根目录运行 `python3 install_skill.py`。

重启 Codex 后输入 `$` 选择技能。更新时重复以上步骤，安装器会备份有变化的旧版本。

## 新增技能

在 `.agents/skills/<技能名>/` 下添加 `SKILL.md`，写明 `name`、`description` 和使用步骤，配套文件放在同一目录。推送到 `main` 后，云端可按需读取，本机重新安装即可。
