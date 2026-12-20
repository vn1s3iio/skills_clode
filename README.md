# skills_clode

新对话可以直接按需读取技能。长期使用同一环境时，也可以[安装到本机或云端](#1-选择安装位置)。

## 云端免安装提示词

把下面整段发给 Codex。只需改最后一行，也可以直接用默认任务查看有哪些技能。

```text
请在本次对话中按需使用我的技能库 https://github.com/vn1s3iio/skills_clode 。
从 main 分支读取 .agents/skills/ 下各一级目录的 SKILL.md，按名称和描述匹配任务。我指定技能名时优先使用该技能。
可用 Git 浅克隆到独立临时目录。不要安装技能、修改环境配置或把技能库复制进当前项目。
完整阅读所选 SKILL.md，按需读取同一版本的配套文件。sync-folders 的 sync_folders.py 位于仓库根目录。
在原项目中完成我的任务，遵守我指定的范围。仅查看时不要上传、提交或更改项目文件。若无法读取仓库或缺少本机访问权限，说明限制，不要假定已执行。
任务：列出可用技能，每个给一个中文使用示例。
```

**替换最后一行的例子**

- `任务：用 study-notes 整理刚才关于电角度的讨论，写入当前项目并更新笔记目录，不提交。`
- `任务：用 sync-folders 检查 vn1s3iio/resume_clode 的 main 分支下 mydocuments 目录最近一次更新，只查远端。`

同一对话后续可直接说技能名和需求。换到新对话时重新粘贴提示词。此方式需要能读取 GitHub，技能不会因此注册到 Codex 的 `$` 菜单。云端无法直接操作 Windows 本机的文件和定时任务。

| 我想做什么 | 选哪个技能 | 在哪里用 |
| --- | --- | --- |
| 把一段对话整理成有日期、有目录的学习笔记 | [`$study-notes`](.agents/skills/study-notes/SKILL.md) | 本机或云端的学习项目 |
| 把电脑上的文件夹定时上传到 GitHub | [`$sync-folders`](.agents/skills/sync-folders/README.md) | Windows 本机 |

## 1. 选择安装位置

### 新建 Codex 云环境后

**每个新环境配置一次 Install script（安装脚本），就可以自动安装全部技能。** 已有这个输入框时，直接粘贴命令即可，无需另开配置对话。

1. 打开「设置 → Codex Cloud → Environments」，选择要使用的环境，进入编辑页面。
2. 找到 **Install script**，把下面整段粘贴进去。如果已有项目安装命令，请保留原内容并把这段追加到末尾。

```bash
(
  set -e
  work=$(mktemp -d)
  git clone --depth 1 --branch main https://github.com/vn1s3iio/skills_clode.git "$work/skills_clode"
  python3 "$work/skills_clode/install_skill.py"
)
```

3. 保存环境设置，按页面提示运行安装或重新构建环境。若页面有 **Save for future chats**，请完成发布。等环境准备好后，选择该环境**新建对话**，已打开的对话可能仍在用旧版本。
4. 在新对话输入 `$`，查看是否能选到 `study-notes` 和 `sync-folders`。也可以直接发送下面这句话。

```text
请检查当前用户 ~/.agents/skills/ 下的 study-notes/SKILL.md、sync-folders/SKILL.md 和 sync-folders/sync_folders.py 是否都存在。只检查，不修改文件。
```

脚本每次执行时从 GitHub 下载 main 分支的当前版本，安装到执行脚本的用户目录。日志中每个技能都显示 `Installed` 或 `Already installed` 表示安装完成。安装不会创建上传任务。

**安装失败时**，先检查环境是否有 Git、Python 3.10+ 和仓库读取权限。若日志显示成功但新对话找不到文件，确认安装脚本和 Codex 使用同一用户目录。

云端可以检查有权限访问的 GitHub 仓库。要定时上传 D 盘的文件，需要在 Windows 本机设置任务。

### Windows 本机安装

1. 准备好 Codex 和 [Python 3.10 或更高版本](https://www.python.org/downloads/windows/)。打开 PowerShell，输入 `py -3 --version` 查看版本。
2. [下载完整 ZIP](https://github.com/vn1s3iio/skills_clode/archive/refs/heads/main.zip)，右键选择「全部解压」。保留里面的 `.agents` 文件夹。
3. 打开解压后的文件夹，双击 `Install-Skill.cmd`。每个技能都显示 `Installed` 或 `Already installed` 就装好了。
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

## 4. 新增技能

在 `.agents/skills/` 下新增一个独立目录，例如 `.agents/skills/paper-reading/SKILL.md`。文件开头写入技能名和用途，正文写使用步骤。示例：

```markdown
---
name: paper-reading
description: 阅读论文并整理研究问题、方法和局限。
---

按研究问题、方法、证据和局限分节总结，注明页码。
```

把配套脚本、模板等放在同一目录下，提交到 main。安装器扫描直接包含 SKILL.md 的一级子目录，跳过隐藏目录和没有入口文件的目录，递归复制配套文件。请勿放入密钥或符号链接。可用 `python3 install_skill.py --help` 查看发现的技能。

不需要修改 Install script。已有云环境需要重新执行上面的克隆和安装命令，或刷新环境以运行安装脚本。只打开新对话不会下载更新。从仓库移除技能不会自动卸载本机副本。

## 常见问题

- **找不到技能？** 检查当前用户的 `~/.agents/skills/` 下是否有对应的技能文件夹和 `SKILL.md`。确认安装和使用 Codex 在同一环境，然后重启 Codex。
- **如何更新？** 重新下载最新版并运行安装器。有差异的旧版本会备份到 `~/.agents/技能名-backups/`。已有定时任务的脚本更新方法见[上传指南](.agents/skills/sync-folders/README.md)。
- **笔记会自动出现在 GitHub 吗？** 单独安装技能不会自动上传。需要明确让 Codex 提交并推送，或在 Windows 设置定时上传。避免两种方式同时写入同一个远端目录。
