# 从 Markdown 导出复习资料

先检查 Pandoc、XeLaTeX 和本机中文字体。在笔记所在目录操作，示例以 README.md 为输入，使用新文件名，避免覆盖已有成果。仅执行所需格式的命令。

```sh
pandoc README.md -f gfm+tex_math_dollars -s --toc --mathml --embed-resources -M title="学习笔记" -o notes.html
pandoc README.md -f gfm+tex_math_dollars --toc --pdf-engine=xelatex -V CJKmainfont="Noto Serif CJK SC" -V geometry:margin=22mm -o notes.pdf
```

- 先检查图片来源，避免嵌入私人资料或下载不可信资源。仅使用可信的输入。Pandoc 旧版不支持 --embed-resources 时用 --self-contained。字体按实际可用名称替换。
- 在临时副本中把 math 围栏改成独立的双美元符号公式，Mermaid 图先渲染为本地图片或改为等价文字流程。多篇合并时统一图片路径、标题层级和内部锚点，移除失效的返回链接。
- 检查 HTML 目录、公式和图片。PDF 用 pdfinfo 检查页数、pdftotext 核对中文内容，有条件时渲染页面检查长公式、代码换行、缺字和分页。缺少依赖时说明限制，可提供可打印 HTML，不能把它称作 PDF。

## 没有 xeCJK 时导出 PDF

已安装 Python Playwright 和 Chromium 时，可从上述独立 HTML 打印 PDF。先确认输出路径可用，按实际位置调整 Chromium 路径。

```python
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
    page = browser.new_page(java_script_enabled=False)
    html = Path("notes.html").read_text(encoding="utf8")
    page.set_content(html.replace("</head>", "<style>pre {white-space:pre-wrap} img {max-width:100%}</style></head>"), wait_until="domcontentloaded", timeout=5000)
    page.pdf(path="notes.pdf", format="A4", print_background=True)
    browser.close()
```
