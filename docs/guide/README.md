# 科研使用指南

如果你已经有一个想法，从这句话开始。把研究问题、现有材料和判断标准换成自己的。

```text
$research-mode 同等推理预算下，多 Agent 的收益会不会只来自独立采样？先查仓库里已有的结果。若无法排除这个解释，交一页提案，写出能区分两种解释的最小对照。不要新增调用。
```

想先弄清做法就问 [研究帮助](../../.agents/skills/research-help/SKILL.md)。它会查下面的对应页，给你一个可发送的请求和出处，等你决定是否执行。

| 现在想做什么 | 按需阅读 |
| --- | --- |
| 第一次使用、找不到入口、接手课题、分章协作 | [01 准备和交接](01-setup.md) |
| 从想法开始、文献查重、推导、反例、设计算法 | [02 问题与理论](02-question.md) |
| 代码、基线、深度学习、服务器、结果分析与迭代 | [03 实现与实验](03-experiments.md) |
| 建检查、复算、失败排查、更新失效证据 | [04 复核与纠错](04-verification.md) |
| 论文、补充材料、模拟审稿、投稿前检查 | [05 写作与审阅](05-writing.md) |
| 论断边界、预算冲突、证据标准、增加规则 | [研究原则](principles.md) |

这些页面也是 [研究模式](../../.agents/skills/research-mode/SKILL.md) 的工作手册。只读与你当前决定相关的部分。反例足以否定命题时就可以停，接手旧稿也可以直接复核。

## 设计出处

入口和按需阅读参考 Lauren Tan 的 [pstack 指南](https://github.com/cursor/plugins/tree/main/pstack/docs/guide) 与 [poteto-help](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/SKILL.md)。把可判定的问题放进验证，依据她的 [11 月工程实践](https://x.com/poteto/status/2118613050462728659)、[AIE 演讲](https://www.youtube.com/watch?v=O_zcc6Xl12g)、[12 月精简规则](https://x.com/poteto/status/2128595523787431957)和[验证清单](https://x.com/poteto/status/2130046873268334977)。只给出目标和验收条件、按需选择研究路径，参考 [Anthropic 对 Agent 工作环境的分析](https://claude.dev/blog/unhobbling-agent-harnesses/)。
