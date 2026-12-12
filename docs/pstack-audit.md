# pstack 全量选型记录

按 [官方源码 c6a1d764](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/README.md) 核对 0.15.51。[插件清单](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/.cursor-plugin/plugin.json) 注册 `skills/` 下 36 个功能与 24 个原则。另查 22 份 Mode 手册和 Benny 单独分发的 3 个技能。点击名称读审计时的原文。此表供维护者查阅，不注入工作会话。

**直接**表示遇到该任务优先读外部原件。**条件**需要特定工具、授权或操作场景。**不接入**表示研究模式不为它安排路径。上游要求超出权限时保留未完成项。这里列出可以使用的场景，源码审计没有替代逐项运行。各项均不随模板打包。

模型或工具更新时重新比对 `pstack/**/SKILL.md` 和 `pstack/skills/poteto-mode/playbooks/*.md`，检查名称、触发条件、外部依赖与改动权限。安装看[指南](guide/01-setup.md)，研究层取舍看[架构](architecture.md)。

## 功能 Skill

| 原件 | 选择 | 触发场景 | 采用依据或限制 |
| --- | --- | --- | --- |
| [architect](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/architect/SKILL.md) | 直接 | 设计评测模块接口 | 先比较两种状态归属。大型或有争议的设计还需 arena |
| [arena](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/arena/SKILL.md) | 条件 | 同一问题有多个值得试的解法 | 隔离候选，按共同标准交叉评判再综合复验。需多模型授权 |
| [automate-me](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/automate-me/SKILL.md) | 不接入 | 个人工作习惯定制 | 依赖个人会话和客户端能力，不在共享仓库采集 |
| [benchmark-checklist](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/benchmark-checklist/SKILL.md) | 直接 | 报告耗时、吞吐或加速比 | 查实际工作量、失败、调优、瓶颈与交替重复。统计推断另做 |
| [blast-radius](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/blast-radius/SKILL.md) | 直接 | 修改公共加载器或评分函数 | 通过真实调用检验破坏范围。论文引用关系另由证据追溯处理 |
| [bro](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/bro/SKILL.md) | 直接 | 组会前要求讲得更直白 | 只简述上一条内容，不增加新事实 |
| [correct](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/correct/SKILL.md) | 直接 | 重复出现脚本或配置错误 | 先在历史错例上证明新检查能失败 |
| [create-formal-verification-skill](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/create-formal-verification-skill/SKILL.md) | 条件 | 代码不变量、重试或并发状态 | 需能运行的验证工具和可被破坏的性质。数学定理另走数学路径 |
| [create-verification-skill](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/create-verification-skill/SKILL.md) | 条件 | 有可运行的科研软件，缺真实行为验证 | 生成软件本地验证、功能地图并实跑。检查论文主张还需来源和分母 |
| [figure-it-out](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/figure-it-out/SKILL.md) | 条件 | 跨阶段工程任务无现成手册 | 可直接用上游规划与决策记录，需支持其审查和委派要求 |
| [how](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/how/SKILL.md) | 条件 | 接手陌生基线，追踪运行路径 | 依赖只读调查能力。结论需要源码锚点 |
| [in-your-own-words](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/in-your-own-words/SKILL.md) | 直接 | 明确需要先复述委托 | 复述后停下，不顺手启动研究 |
| [interrogate](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/interrogate/SKILL.md) | 条件 | 挑战评测代码和重要变更 | 多视角审查需独立上下文。代码评审不能代替学术评审 |
| [ketchup](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/ketchup/SKILL.md) | 条件 | 返回长会话后查需要决定的事 | 从实际进展提炼决定和风险，需会话可见 |
| [ketchup-video](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/ketchup-video/SKILL.md) | 不接入 | 制作个人进展视频 | 渲染和客户端依赖对科研交付无必要 |
| [maintain-formal-verification-skill](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/maintain-formal-verification-skill/SKILL.md) | 条件 | 实现变化后复查既有性质 | 核对模型与代码同步点，区分建模偏差和实现缺陷 |
| [maintain-verification-skill](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/maintain-verification-skill/SKILL.md) | 条件 | 软件功能变化后更新验证 | 需要现有功能地图、源码核对和实际驱动。不能默认重跑训练 |
| [make-bot-ui](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/make-bot-ui/SKILL.md) | 不接入 | 配置 Cursor 特定机器人 | 依赖平台操作和服务配置，与科研模板无关 |
| [no-comments](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/no-comments/SKILL.md) | 条件 | 显式要求审查工程注释 | 需专门审查代理。保留数学依据、数据假设和复现说明 |
| [no-prose](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/no-prose/SKILL.md) | 条件 | 维护规则、技能，检查额外上下文收益 | 先机械化，再按上游盲测条件删减。没有消融不能声称提效 |
| [poteto-help](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-help/SKILL.md) | 直接 | 查 pstack 自身用法 | 按上游索引核对原件。科研指南由 research-help 解释 |
| [poteto-mode](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/SKILL.md) | 条件 | 完整的软件实现、调试、重构 | 复用工程入口和依赖。缺委派能力或无发布授权时只选择合适的单项 |
| [recall](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/recall/SKILL.md) | 条件 | 本人跨会话接手 | 限获准的当前工作区历史，跨人交接以仓库为准 |
| [reflect](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/reflect/SKILL.md) | 条件 | 用户要求复盘并改进长期规则 | 核对会话和可写目标。不要直接改插件缓存 |
| [reframe](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/reframe/SKILL.md) | 直接 | 研究问题混用了相邻学科的概念 | 从原材料区分术语，核实来源，说明类比失效处 |
| [setup-pstack](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/setup-pstack/SKILL.md) | 条件 | 设置外部工程角色和预算 | 用户在支持的客户端单独配置，科研 setup 不代写全局设置 |
| [sharpen](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/sharpen/SKILL.md) | 直接 | 用户只想打磨问题 | 围绕一手材料、方法和外部验证改写请求，不扩大范围 |
| [show-me-your-work](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/show-me-your-work/SKILL.md) | 条件 | 需可审查的长期决策记录 | 用上游脚本和独立复核，需可访问本次会话与模型 |
| [statechart](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/statechart/SKILL.md) | 条件 | 解释形式化模型的轨迹或证明依赖 | 检查工具版本和可用性，图本身不能证明定理 |
| [swarm](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/swarm/SKILL.md) | 条件 | 并行覆盖独立文献或证据切片 | 需明确分区、隔离输出、可用的代理和预算 |
| [tdd](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/tdd/SKILL.md) | 直接 | 修复有廉价重现路径的代码错误 | 先看到失败再修复。跨客户端适配包可能名为 tdd-pstack |
| [teach](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/teach/SKILL.md) | 条件 | 解释基线代码和设计原因 | 组合 how 和 why，检查模型与调查能力 |
| [technical-writing](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/technical-writing/SKILL.md) | 直接 | 写方法文档、复现实验说明 | 保留真实符号和单一写作目的。科学证据由研究者核查 |
| [typescript-best-practices](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/typescript-best-practices/SKILL.md) | 条件 | TS 或 TSX 研究工具 | 仅在该语言的工程任务中使用 |
| [unslop](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/unslop/SKILL.md) | 直接 | 删去空话、润色稿件 | 改表达时保留量词、局限和原始结论 |
| [why](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/why/SKILL.md) | 直接 | 追查基线参数的设计依据 | 从提交和讨论中区分原始理由与推断 |

## 原则 Skill

| 原件 | 选择 | 触发场景 | 采用依据或限制 |
| --- | --- | --- | --- |
| [principle-attack-the-premise](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-attack-the-premise/SKILL.md) | 直接 | 同一前提下两次修复失败 | 明确前提并用反例检验 |
| [principle-boundary-discipline](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-boundary-discipline/SKILL.md) | 直接 | 引入外部数据或评测接口 | 在边界检查格式和取值，内部只用已核实的数据 |
| [principle-build-the-lever](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-build-the-lever/SKILL.md) | 直接 | 批量复算或检查多张表 | 先核首例，再用可重跑工具复验 |
| [principle-encode-lessons-in-structure](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) | 直接 | 同类检查屡次依靠提醒 | 优先转成测试或约束 |
| [principle-exhaust-the-design-space](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-exhaust-the-design-space/SKILL.md) | 条件 | 新交互或架构缺少先例 | 有原型预算和具体比较维度时再探索候选 |
| [principle-experience-first](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-experience-first/SKILL.md) | 条件 | 设计科研工具的交互 | 按使用者体验判断，不能决定科学结论 |
| [principle-explain-the-number](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-explain-the-number/SKILL.md) | 直接 | 采纳性能或评测结果 | 先定决定阈值，排除噪声、跳算和不公平配置 |
| [principle-fix-root-causes](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-fix-root-causes/SKILL.md) | 直接 | NaN 或指标异常 | 定位最早错误，不以忽略样本消除症状 |
| [principle-foundational-thinking](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-foundational-thinking/SKILL.md) | 直接 | 建立实验输入和记录格式 | 确定访问方式和并发所有权 |
| [principle-guard-the-context-window](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-guard-the-context-window/SKILL.md) | 条件 | 长日志或批量材料 | 分区并保留原件位置，委派需有预算 |
| [principle-laziness-protocol](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-laziness-protocol/SKILL.md) | 直接 | 引入新服务或工具前 | 先确认已有工具是否可满足 |
| [principle-make-operations-idempotent](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-make-operations-idempotent/SKILL.md) | 直接 | 作业中断后恢复 | 按已落地的结果决定补做范围 |
| [principle-migrate-callers-then-delete-legacy-apis](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | 条件 | 内部复算接口改变 | 只用于能一起迁移的调用者，保留已发表版本 |
| [principle-minimize-reader-load](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-minimize-reader-load/SKILL.md) | 直接 | 组织共享研究代码 | 缩短读者追溯数据来源的路径 |
| [principle-model-the-domain](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-model-the-domain/SKILL.md) | 直接 | 多次尝试对应不同运行状态 | 用数据结构表达状态，避免多个标记矛盾 |
| [principle-never-block-on-the-human](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-never-block-on-the-human/SKILL.md) | 条件 | 已有授权内的可逆工作 | 不能把推理额度、提交作业或发布视为免费操作 |
| [principle-outcome-oriented-execution](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-outcome-oriented-execution/SKILL.md) | 条件 | 已计划的多阶段迁移 | 围绕最终验收推进，保留历史结果 |
| [principle-prove-it-works](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-prove-it-works/SKILL.md) | 直接 | 交付结果前 | 核对最终稿和原始产物 |
| [principle-redesign-from-first-principles](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-redesign-from-first-principles/SKILL.md) | 直接 | 引入新研究约束 | 从新前提复查全部依赖 |
| [principle-separate-before-serializing-shared-state](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) | 直接 | 多人并行写作或跑种子 | 每人独立文件和运行目录，读取时汇合 |
| [principle-sequence-verifiable-units](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-sequence-verifiable-units/SKILL.md) | 直接 | 多步迁移或对照实验 | 先有基线，逐单元核对 |
| [principle-subtract-before-you-add](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-subtract-before-you-add/SKILL.md) | 直接 | 换题、改结构 | 先移除失效的样例和旧指针 |
| [principle-test-behavior-not-implementation](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) | 直接 | 写复核测试 | 应能检出错结论并容许等价实现 |
| [principle-type-system-discipline](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-type-system-discipline/SKILL.md) | 条件 | 设计有类型的指标接口 | 区分单位和无效状态，按项目语言使用 |

## 工程 Playbook

| 原件 | 选择 | 触发场景 | 采用依据或限制 |
| --- | --- | --- | --- |
| [authoring-a-skill](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) | 条件 | 新增项目专属技能 | 需宿主的编写工具、检查和适用的交付权限 |
| [autonomous-run](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/autonomous-run.md) | 条件 | 无人值守的软件任务 | 只有终点、资源和重试边界明确才考虑 |
| [autopilot-full](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/autopilot-full.md) | 不接入 | 批量自动合入软件 | 模板不预授合并权限 |
| [autopilot-stack](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) | 不接入 | 多层软件 PR 自动维护 | 依赖云代理和堆叠变更 |
| [babysit](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/babysit.md) | 条件 | 用户要求照看软件 PR | 需可用的持续监控与实际待处理检查 |
| [bug-fix](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/bug-fix.md) | 条件 | 修实验代码缺陷 | 核实真实运行入口、重现路径和上游委派条件 |
| [eval](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/eval.md) | 条件 | 比较提示词或技能 | 满足盲测、记录和隔离要求时用，不能替代领域实验设计 |
| [feature](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/feature.md) | 条件 | 实现新训练或分析模块 | 需符合工程分工与交付约定 |
| [hillclimb](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/hillclimb.md) | 条件 | 指标稳定的优化 | 先冻结目标和预算，独立确认集不用于搜索 |
| [investigation](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/investigation.md) | 直接 | 只读调查基线差异 | 以出处回答，保持只读 |
| [multi-phase-plan](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) | 条件 | 跨模块工程规划 | 以可独立验收的改动拆分 |
| [opening-a-pr](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) | 条件 | 提交代码或论文变更 | 须具备目标仓库权限 |
| [pause-safely](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/pause-safely.md) | 条件 | 显式暂停当前工作 | 确认允许的持久化位置，不用临时笔记代替多人交接 |
| [perf-issue](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/perf-issue.md) | 条件 | 吞吐量或内存回退 | 在真实执行路径上测量，先保结果等价 |
| [prototype](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/prototype.md) | 条件 | 比较可丢弃的实现 | 隔离试验代码，不能按正式证据报告 |
| [refactoring](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/refactoring.md) | 条件 | 重构实验工具 | 固定行为契约并比较新旧产物 |
| [runtime-forensics](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) | 条件 | 交互式研究软件运行故障 | 需相应进程与可用的观测工具 |
| [session-pickup](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/session-pickup.md) | 条件 | 本人续接工程会话 | 需对应会话记录。其他成员从可共享证据接手 |
| [shipping](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/shipping.md) | 不接入 | 软件发布和批量合并 | 科研审阅不自动发布或投稿 |
| [trace-forensics](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/trace-forensics.md) | 条件 | 分析已有性能轨迹 | 核对格式、采样窗口和源码映射 |
| [visual-parity](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/visual-parity.md) | 不接入 | 复刻产品 UI | 论文排版验收无此要求 |
| [worktree-cleanup](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) | 不接入 | 清理开发工作区 | 不能默认删除其他研究者的现场 |

## Benny 自动化包

| 原件 | 选择 | 触发场景 | 采用依据或限制 |
| --- | --- | --- | --- |
| [setup-benny](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/automations/benny/skills/setup-benny/SKILL.md) | 不接入 | 配置反馈机器人 | 需要 Slack、工单、控制适配器与自动化配置 |
| [triage-issue-reports](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/automations/benny/skills/triage-issue-reports/SKILL.md) | 不接入 | 自动分流 Slack 反馈 | 受指定线程和工单交接约束，研究问题不走此通道 |
| [reproduce-and-fix-issues](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md) | 不接入 | 按反馈重现 UI 故障 | 依赖可信分类标记与真实应用控制 |
