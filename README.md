# 科研协作模板

一个课题一个私有仓库。人和 Agent 用 Issue 认领任务，分章节写作，在 PR 里复核证据。第一次练习可以离线完成，不需要 GPU、模型账号或实验室服务。

## 当前课题

> 创建课题后，先把标题和下面三行换成真实内容。当前是一组虚构观测。

- **研究问题**　一个方法通过的任务更多，它是否通过了另一个方法能完成的全部任务？
- **当前判断**　不能这样推断。任务 C 给出反例，见 [EX-01](research/evidence/EX-01.md)。
- **下一步**　请另一位同学按[原始表格](experiments/example/paired.tex)独立核对分歧，记录在哪些条件下结论成立。

## 第一次使用

1. 在 GitHub 选择 **Use this template → Create a new repository**。仅复制默认分支，选择 **Private**。在新仓库邀请课题成员，确认哪些数据允许上传。
2. 各自克隆新仓库。在 Issues 用[任务模板](.github/ISSUE_TEMPLATE/task.md)分工，按[三人协作示例](CONTRIBUTING.md)各自开分支。
3. 在仓库根运行 `make check`，打开 `build/main.pdf`。应得到一页英文样稿，包含表 1、五个章节和一条文献。刻意在副本里改动一行冻结数据，确认 `make verify` 报错。
4. 提交第一份 PR。启用 GitHub Actions 后，在对应运行的 Artifacts 下载 `manuscript`。复核人查看 PDF、核对证据并反馈。

本地需要 Make、shasum、latexmk 和含 pdfLaTeX、BibTeX、geometry 的 TeX Live。只核对输入用 `make verify`，只编译用 `make paper`。没有 TeX 环境时可以直接使用 CI 产物。示例稿按英文排版，中文论文请换用相应文档类、字体和编译引擎。

## 去哪里找

| 要做的事 | 入口 |
| --- | --- |
| 开工或接手 | 当前 Issue、[协作约定](CONTRIBUTING.md)、[Agent 入口](AGENTS.md) |
| 改正文或参考文献 | [章节](paper/sections/)、[主文件](paper/main.tex)、[文献库](paper/references.bib) |
| 记录结论和反例 | 复制[主张模板](research/evidence/TEMPLATE.md)到同目录，每项主张一个文件 |
| 记录实验、数据和限制 | [实验约定](experiments/README.md)、[验证说明](evaluation/README.md) |
| 独立复核 | [复核 Skill](.agents/skills/reproduce-claim/SKILL.md)，也可以直接按文档操作 |

## 换成真实课题

替换样稿、示例文献和证据 EX-01，按[验证说明](evaluation/README.md)一起替换示例输入与检查清单。用 `git grep -n EX-01` 找遗漏引用。保留已用于真实结论的历史证据。仓库模板不附带成员、密钥、分支保护或服务器权限。

只将适合所有仓库成员与 CI 读取的内容纳入版本控制。原始数据、日志和权重留在授权存储。检查通过只能说明登记的输入未变、稿件可编译且引用可解析。作者和复核人仍需检查科学结论。
