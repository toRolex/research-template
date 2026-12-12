# 01　准备和交接

在模板页选 **Use this template → Create a new repository**，选私有仓库。在新课题里邀请成员。每人用自己的账号和独立工作目录，打开含 [Makefile](../../Makefile) 的仓库根目录。

## 找到三个入口

支持仓库级 `.agents/skills/` 的客户端可在新会话发现下列技能。示例采用 Codex 写法。若当前工作区打开的是课题的上级目录，改从课题目录开启会话。仍未发现时，可直接让能读文件的 Agent 阅读对应入口，再发请求。

| 入口 | 用途 |
| --- | --- |
| [`$setup-research`](../../.agents/skills/setup-research/SKILL.md) | 接手仓库，检查环境，按要求填写课题 |
| [`$research-help`](../../.agents/skills/research-help/SKILL.md) | 只查用法和例子 |
| [`$research-mode`](../../.agents/skills/research-mode/SKILL.md) | 完成指定的研究工作 |

```text
$setup-research 我们要研究排序算法在大量重复键下是否稳定。先检查仓库，再把这个问题写入首页。只用已有代码，保留样稿。
```

接手已有课题也可只说“只读盘点，不改文件、不运行”。换题后，样稿仍是示范，直到你替换了对应的验证和论文。

## 复核第一份样稿

在可信的新副本根目录运行 `make check`。需要 Make、shasum、uv、Python 3.9+ 和带 latexmk、BibTeX、geometry 的 TeX Live。预期得到一页英文稿 `build/main.pdf`。核对表 1 的任务 C。若找不到 latexmk，先查课题指定的 TeX 环境。没有 TeX 时可先运行 `make verify`，也可从 [GitHub Actions](../../.github/workflows/check.yml) 对应提交下载 PDF。

[原版 pstack](https://github.com/cursor/plugins/tree/main/pstack) 和 [No More Math](https://github.com/toRolex/no-more-math) 由使用者按需配置。它们没有随课题复制。只想使用已有工具时无需安装它们。运行特殊证明、训练或私有数据任务仍需相应环境与权限。

## 三个人一起工作

开 Issue 写清问题、负责人、可改文件和验收方法。两位作者分别在自己的分支修改[问题](../../paper/sections/introduction.tex)和[方法](../../paper/sections/method.tex)。第三人从原表盲算后看结果段。指定一人整合主文件和文献库。PR 留下提交、证据、检查结果和下一步，合并后再看最终 PDF。

[回到指南](README.md) · [建立验证](04-verification.md)
