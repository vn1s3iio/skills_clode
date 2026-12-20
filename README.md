# skills_clode

给 Codex 装两个中文技能。装好后，在自己的项目里输入 `$` 选择技能，再用中文说想做什么。

| 我想做什么 | 选哪个技能 | 在哪里用 |
| --- | --- | --- |
| 把一段对话整理成有日期、有目录的学习笔记 | [`$study-notes`](.agents/skills/study-notes/SKILL.md) | 本机或云端的学习项目 |
| 把电脑上的文件夹定时上传到 GitHub | [`$sync-folders`](.agents/skills/sync-folders/README.md) | Windows 本机 |

## 1. 安装一次

**Windows 用户**

1. 准备好 Codex 和 [Python 3.10 或更高版本](https://www.python.org/downloads/windows/)。打开 PowerShell，输入 `py -3 --version` 查看版本。
2. [下载完整 ZIP](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip)，右键选择「全部解压」。保留里面的 `.agents` 文件夹。
3. 打开解压后的文件夹，双击 `Install-Skill.cmd`。两个技能都显示 `Installed` 或 `Already installed` 就装好了。
4. 重新打开 Codex，打开你想保存笔记的项目，新建对话。输入 `$`，看看能否找到 `study-notes` 和 `sync-folders`。

安装只复制技能文件。首次安装不会上传文件，也不会创建定时任务。

<details>
<summary>只想装一个技能，或者在 macOS、Linux、Codex 云环境中使用</summary>

在解压后的仓库根目录打开终端。Windows PowerShell 下任选一行。

```powershell
py -3 .\install_skill.py study-notes
py -3 .\install_skill.py sync-folders
```

macOS、Linux 或云环境需要 Python 3.10+。在仓库根目录运行以下命令，末尾也可以加单个技能名。

```sh
python3 install_skill.py
```

如果云环境每次都会重建，可以把以下命令放进环境安装脚本。需要 Git 和仓库读取权限。

```sh
(
  set -e
  work=$(mktemp -d)
  git clone --depth 1 https://github.com/vn1s3iio/skills_clode.git "$work/skills_clode"
  python3 "$work/skills_clode/install_skill.py"
)
```

每个环境分别安装。云端可以检查有权限读取的 GitHub 仓库，无法直接读取你电脑的 D 盘。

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
