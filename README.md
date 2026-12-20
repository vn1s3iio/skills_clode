# skills_clode

给 Codex 装两个中文技能。装好后，在自己的项目里输入 `$` 选择技能，再用中文说想做什么。

| 我想做什么 | 选哪个技能 | 在哪里用 |
| --- | --- | --- |
| 把一段对话整理成有日期、有目录的学习笔记 | [`$study-notes`](.agents/skills/study-notes/SKILL.md) | 本机或云端的学习项目 |
| 把电脑上的文件夹定时上传到 GitHub | [`$sync-folders`](.agents/skills/sync-folders/README.md) | Windows 本机 |

## 1. 选择安装位置

### 新建 Codex 云环境后

**每个独立的云环境都要单独配置一次。** 在 Windows 或另一个云环境装过，不能保证新环境里也有。只用云端的用户完成下面三步即可，跳过 Windows 安装。

**第一步 · 打开环境设置对话**

进入「设置 → Codex Cloud → Environments」，选择刚创建的环境，打开它的配置对话（Setup）。保留你平时学习用的项目仓库，确保环境能读取 `vn1s3iio/skills_clode`。如果仓库是私有的，请在环境设置里授权读取。

**第二步 · 把下面这段话发给配置对话里的 Codex**

```text
请在这个云环境中安装 study-notes 和 sync-folders 两个技能，供以后的新对话使用。
如果已有 vn1s3iio/skills_clode 仓库，就使用现有副本，否则克隆到临时目录。
用当前用户运行仓库根目录的 python3 install_skill.py。
检查 ~/.agents/skills/ 下两个技能各自的 SKILL.md 和 sync-folders/sync_folders.py。
请告诉我检查结果。不要改我的项目代码，不要上传文件或创建定时任务。
```

如果提示需要应用仓库或网络权限，核对后选择 **Apply to this chat**，再继续安装。安装成功时，两项应分别显示 `Installed` 或 `Already installed`。

**第三步 · 保存环境，再开新对话验证**

等安装和检查完成，在配置页面选择 **Save for future chats**（保存供以后使用）。等发布完成后，用这个环境**新建对话**，分别发送下面两条消息。

```text
$study-notes 介绍一下笔记的目录结构，先不要写文件。
```

```text
$sync-folders 介绍一下云端可以检查哪些上传信息，不要执行上传。
```

确认两个技能都能被识别后，以后用这个已保存的环境开新对话就可以直接调用。**只在普通对话里安装，文件可能不会保留到新对话。** 发布前已经打开的对话也不会自动切换版本。

<details>
<summary>找不到技能，或想手动安装？</summary>

在新对话里让 Codex 检查以下三个文件。缺少文件时，先确认选中了刚发布的环境，再回到配置对话补装并重新保存。

```text
~/.agents/skills/study-notes/SKILL.md
~/.agents/skills/sync-folders/SKILL.md
~/.agents/skills/sync-folders/sync_folders.py
```

如果配置页面提供安装脚本（Setup script）输入框，也可以把以下命令追加到原有脚本中。需要 Git、Python 3.10+ 和仓库读取权限。保存脚本后还要实际运行并检查结果，再发布环境。

```sh
(
  set -e
  work=$(mktemp -d)
  git clone --depth 1 https://github.com/vn1s3iio/skills_clode.git "$work/skills_clode"
  python3 "$work/skills_clode/install_skill.py"
)
```

</details>

云端的 `$sync-folders` 可以检查有权限访问的 GitHub 仓库。要定时上传电脑 D 盘的文件，还需要在 Windows 本机设置任务。

### Windows 本机安装

1. 准备好 Codex 和 [Python 3.10 或更高版本](https://www.python.org/downloads/windows/)。打开 PowerShell，输入 `py -3 --version` 查看版本。
2. [下载完整 ZIP](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip)，右键选择「全部解压」。保留里面的 `.agents` 文件夹。
3. 打开解压后的文件夹，双击 `Install-Skill.cmd`。两个技能都显示 `Installed` 或 `Already installed` 就装好了。
4. 重新打开 Codex，打开你想保存笔记的项目，新建对话。输入 `$`，看看能否找到 `study-notes` 和 `sync-folders`。

安装只复制技能文件。首次安装不会上传文件，也不会创建定时任务。

<details>
<summary>只想装一个技能，或者在 macOS、Linux中使用</summary>

在解压后的仓库根目录打开终端。Windows PowerShell 下任选一行。

```powershell
py -3 .\install_skill.py study-notes
py -3 .\install_skill.py sync-folders
```

macOS、Linux 需要 Python 3.10+。在仓库根目录运行以下命令，末尾也可以加单个技能名。

```sh
python3 install_skill.py
```

</details>

## 2. 试着写第一篇笔记

在刚学完一个知识点的对话里，直接发送下面这句话。

```text
$study-notes 把刚才学的内容整理到笔记里。保留关键推导，用一个例子串起来，更新总览。只写笔记，不改源码。
```

如果你在新对话里，可以把学习内容一起发给 Codex。可以直接试这条。

```text
$study-notes 帮我记一篇「电频率与电角度」。每秒更新 10000 次，电频率 7 Hz，每次增加 0.252°。写清这个数字怎么算出来的。
```

在没有既有笔记结构的项目中，打开 `notes/00-overview/README.md`，点击标题就能进入对应模块。下面是一种目录结构。

```text
notes/
├── 00-overview/README.md       总览、日期和链接
└── 01-electrical-angle/README.md  公式、推导和算例
```

以后补充同一篇，直接说 `$study-notes 在电频率这篇里补上角度回绕，其他部分保持不变。`

## 3. 需要定时上传时再设置

在 Windows 本机安装 [Git for Windows](https://git-scm.com/download/win)，准备一个你有写入权限的 GitHub 仓库。把下面的路径、用户名和仓库名换成自己的。

```text
$sync-folders 新建 notes 任务，每天 20:00 把 D:\Notes 上传到 我的用户名/我的仓库 的 main 分支 notes 目录。
```

先核对目标仓库是否公开、文件清单里有没有隐私资料。确认后在本机输入 `YES`，工具会立即上传一次，并创建 Windows 计划任务。

**以后新增的文件也可能上传，包括被 .gitignore 忽略的文件。** 请把密钥和私人资料移到同步目录外。定时运行时电脑需要开机、联网且用户已登录。

```text
$sync-folders 查看 notes 最近一次上传结果
$sync-folders 把 notes 改成每周日 18:00
$sync-folders 暂停 notes
```

[查看手动上传、排除文件、删除规则和故障排查](.agents/skills/sync-folders/README.md)

## 常见问题

- **找不到技能？** 检查当前用户的 `~/.agents/skills/` 下是否有对应的技能文件夹和 `SKILL.md`。确认安装和使用 Codex 在同一环境，然后重启 Codex。
- **如何更新？** 重新下载最新版并运行安装器。有差异的旧版本会备份到 `~/.agents/技能名-backups/`。已有定时任务的脚本更新方法见[上传指南](.agents/skills/sync-folders/README.md)。
- **笔记会自动出现在 GitHub 吗？** 单独安装技能不会自动上传。需要明确让 Codex 提交并推送，或在 Windows 设置定时上传。避免两种方式同时写入同一个远端目录。
