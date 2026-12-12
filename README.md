# 科研写作模板

用 **Use this template** 创建私有仓库。把下面的问题换成课题想法，补充可用材料、权限和预算。多人按 Issue 认领[章节](paper/sections/)，在 PR 交接证据和待决问题。

> 一个方法通过的任务更多，就一定覆盖另一个方法通过的所有任务吗？请用已有材料写成论文初稿，标出反例和局限。

交付 [LaTeX 稿](paper/main.tex)、PDF 和关键主张的依据。证据不足时写提案，标明待验证内容。新实验、付费调用和发布需另行授权。

## 复核样稿

`make check` 核对[合成观测](evidence/EX-01.csv)的指纹，用[复算脚本](evidence/EX-01.py)重建表格和结论，逐行比对[结果段](paper/sections/results.tex)，再编译并检查引用。差异见构建日志，复核人判断数据来源和推论是否可信。

本地需 Make、shasum、uv、Python 3.9+ 和含 latexmk、BibTeX、geometry 的 TeX Live。打开 `build/main.pdf`，或从 GitHub Actions 下载 `manuscript`。

换题时一起替换样稿、`evidence/` 和 [Makefile](Makefile) 的 `verify` 目标。纯提案可先用 `make paper`。受限数据只留授权引用。
