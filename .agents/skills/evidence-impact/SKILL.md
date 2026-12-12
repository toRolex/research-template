---
name: evidence-impact
description: 反查原始证据、引理或指标变更影响的下游表格与科学主张。
disable-model-invocation: true
---

# 证据影响范围

从发生变化的输入、公式、代码或引理及其前后版本出发。搜运行号、路径、标签和指标名，再读实际导入、生成与引用关系。对没有直接引用的摘要数字、同义表述和补充材料做一次实质比对。必要时使用 pstack 的 `blast-radius` 查软件影响，数学引理用 `lemma-blast-radius`，按[依赖解析](../research-mode/external.md)定位。

按[来源链](../research-mode/principles/lineage.md)交付最小列表。每行指明改变的原件、依赖路径、受影响的表格或句子、理由、最小复核动作。注明一项不受影响的判断及依据。无法定位的关系标未知。

例如 EX-01 的 C 行改变时，复查 Team 总数、覆盖反例和表 1。它不会改变文献的作者和年份。只请求分析时不修改原始数据或自动补跑。
