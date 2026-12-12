# 课题仓库和研究模式怎样配合

## 1　课题仓库的边界

![课题仓库、个人环境与实验室资源](images/workspace.svg)

| 谁维护 | 负责什么 | 真实入口 |
| --- | --- | --- |
| 研究者 | 问题、可用材料、预期交付、授权和预算 | [课题首页](../README.md)、Issue 或用户给定的任务 |
| 合作者 | 各自的分支与章节，PR 交接原件和限制 | [主稿](../paper/main.tex)、[分章](../paper/sections/)、[文献](../paper/references.bib) |
| 课题 | 项目实现、实验配置、数据引用、复算与证明 | 已有源码、[示例证据](../evidence/)、[验证入口](../Makefile)、[CI](../.github/workflows/check.yml) |
| 模板 | 本地研究增量、按需手册和示例 | [技能目录](../.agents/skills/)、[十二章指南](guide/README.md) |
| 成员个人环境 | pstack 工程能力、可选的 No More Math、编译器和账户 | [Not shipped here](guide/01-setup.md) |
| 实验室 | 队列、隔离、存储、备份、额度和真实作业状态 | [运行指南](guide/09-servers.md) |

从 GitHub 模板生成独立仓库后，成员按任务共享版本和证据。每个项目自己选择算法、软件栈和评测。生成的副本不会跟随模板自动更新。没有额外控制服务，模板也不分配 GPU。

## 2　研究模式如何找到方法

![由用户意图选择执行手册和依据](images/routing.svg)

[Setup](../.agents/skills/setup-research/SKILL.md) 检查环境并提示外部依赖。[Help](../.agents/skills/research-help/SKILL.md) 读指南和适用的真实来源，返回出处和下一条请求。[Mode](../.agents/skills/research-mode/SKILL.md) 按目标选一份手册，遇到风险才读原则正文。各自从所在文件解析相对路径。指南不代替执行手册。

### 模板分发的专门能力

| 起点与条件 | 读取的文件 | 返回证据 |
| --- | --- | --- |
| [文献](../.agents/skills/research-mode/playbooks/literature.md) · 检索或查新 | [research-literature](../.agents/skills/research-literature/SKILL.md) | 最接近工作、原文定位、重合与未知 |
| [设计](../.agents/skills/research-mode/playbooks/design.md) · 存在竞争解释 | [research-design](../.agents/skills/research-design/SKILL.md) | 可区分的对照及停止条件 |
| [执行](../.agents/skills/research-mode/playbooks/run.md) · 提交或断线 | [research-run](../.agents/skills/research-run/SKILL.md) | 可查的作业状态和下一步 |
| [分析](../.agents/skills/research-mode/playbooks/analysis.md) · 判断结果 | [research-analysis](../.agents/skills/research-analysis/SKILL.md) | 分母、成本、不确定性和失效条件 |
| [验证](../.agents/skills/research-mode/playbooks/verify.md) · 新科研主张 | [create-research-verification](../.agents/skills/create-research-verification/SKILL.md) | 从原件重放的检查及正反例 |
| 复算依赖变化 | [maintain-research-verification](../.agents/skills/maintain-research-verification/SKILL.md) | 区分输入修订、验证器过时、主张被推翻 |
| 只问改变会影响什么 | [evidence-impact](../.agents/skills/evidence-impact/SKILL.md) | 受影响和可保留的语句、图表与依据 |
| [写作](../.agents/skills/research-mode/playbooks/write.md) · 提案或论文 | [research-writing](../.agents/skills/research-writing/SKILL.md) | 源文件、可用的 PDF、补充材料 |
| [评审](../.agents/skills/research-mode/playbooks/review.md) · 审阅和回应 | [research-review](../.agents/skills/research-review/SKILL.md) | 逐项异议、证据与合规缺口 |

另有[开题](../.agents/skills/research-mode/playbooks/start.md)、[交接](../.agents/skills/research-mode/playbooks/handoff.md)、[数学](../.agents/skills/research-mode/playbooks/theory.md)、[软件实现](../.agents/skills/research-mode/playbooks/implementation.md)。能用现成工具和外部原件的地方不再设包装 Skill。

[原则目录](../.agents/skills/research-mode/principles/)按条件拆成主张范围、授权、公平比较、独立复核与来源追踪。原版 pstack 的通用原则仍从外部读取。[依赖解析规则](../.agents/skills/research-mode/external.md)区分实际安装、网页参考和缺失能力。

### 上下文与兼容性

- 上游默认插件的 60 个技能中，除 setup-pstack 外均标记 `disable-model-invocation: true`。本模板的三个入口和九个下游能力都采用显式策略。主入口按路径读取需要的文件，避免依赖模型自动调用。文件可以被列出，实际界面不保证只显示三个名称。
- 对支持该字段的客户端使用 [disable-model-invocation](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill)。Codex 另外读取各技能的 `agents/openai.yaml` 中的 [allow_implicit_invocation](https://developers.openai.com/codex/skills/) 设置。宿主可能限制发现路径或忽略元数据。只有原件可读且工具可用时才能报告使用成功。
- 手册和原则使用普通 Markdown，未注册额外命令。只有仓库链接校验、样例复算和编译进入 CI。自动化不会发起科研任务或调用收费模型。

### 来源和取舍

首先核对 [pstack 的具体版本和逐项选择](pstack-audit.md)。[Poteto 的指南](https://github.com/cursor/plugins/tree/main/pstack/docs/guide)提供入口和分层方式。[11 月讨论](https://x.com/poteto/status/2118613050462728659)、[演讲](https://www.youtube.com/watch?v=O_zcc6Xl12g)、[12 月删减规则](https://x.com/poteto/status/2128595523787431957)和[验证实践](https://x.com/poteto/status/2130046873268334977)支持先用可运行检查、再判断额外说明是否有效。[Anthropic](https://claude.dev/blog/unhobbling-agent-harnesses/)讨论了为何不强制固定分工。

| 参考原件 | 这里吸收什么 | 留在外部或舍去什么 |
| --- | --- | --- |
| [Research-OS-Studio 的研究委托](https://github.com/toRolex/Research-OS-Studio/tree/1c872578ee5f500331e7c1c6c3cbf7df8dd972a7/skills/general/research-os) | 在同一授权与预算下切换任务 | 不复制模型表、通用组织能力和多份委托副本 |
| [选题与查新](https://github.com/toRolex/Research-OS-Studio/tree/1c872578ee5f500331e7c1c6c3cbf7df8dd972a7/skills/idea-cycle)、[实验和结果判读](https://github.com/toRolex/Research-OS-Studio/tree/1c872578ee5f500331e7c1c6c3cbf7df8dd972a7/skills/validation-cycle) | 查最接近原文、观察与提交分开、逐主张判定 | 不沿用固定查询数、强制委派和通用软件验证副本 |
| [写作与复核](https://github.com/toRolex/Research-OS-Studio/tree/1c872578ee5f500331e7c1c6c3cbf7df8dd972a7/skills/writing-cycle) | 查引用、结论强度、评审和修订分离 | 编译用现有工具，语言润色复用 pstack |
| [No More Math](https://github.com/toRolex/no-more-math/tree/ce716420ea002d0202e87ef2e1c3b2f9b3af3e93/skills) | 题面保真、证明缺口、见证重放、正反校准 | 专业数学技能外置，不把完整形式化流程套给所有论文 |

### 如何验收一次改动

在干净副本运行 `uv run --no-project --with pyyaml==6.0.4 python tests/check_routes.py` 和 `make check`。前者核对路径与显式策略，后者复算示例并生成 PDF。它们不能证明模型真的选对路径。

可用 Codex 的 `skills/list` 检查根目录和 `paper/` 的技能发现情况。另在隔离副本增加一个允许隐式调用的对照技能，用 `codex debug prompt-input 'hello'` 检查默认上下文。对照应当出现，本仓 12 个名称应当缺席。这个检查只覆盖该版本的默认输入。显式调用请在客户端选择技能，核对实际读取的路径。

新会话再按[验证章节](guide/07-verification.md)换一组输入并故意改错分母。还应检查帮助是否只答、数学反例能否与程序测试分开、断线后是否会重复提交。比较额外提示的收益时固定任务、模型和预算，检查实际读取路径并盲评产物。没有这些实验时不报告节省的 token 或胜率。
