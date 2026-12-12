# 科研写作模板

用 **Use this template** 创建私有课题仓库。把下面的问题换成你的想法，补充可用材料、权限和预算。多人按 Issue 认领章节，在 PR 里交接证据和待决问题。

> 示例问题：一个方法通过的任务更多，就一定覆盖另一个方法通过的所有任务吗？

交付 [LaTeX 稿](paper/main.tex)、PDF 和关键主张的出处。只有想法时写成提案，区分假设和已验证结果。新实验、付费调用和发布需另行授权。

在仓库根运行 `make check`，打开 `build/main.pdf`。需 Make、shasum 和含 latexmk、BibTeX、geometry 的 TeX Live。也可从 GitHub Actions 下载 `manuscript`。
