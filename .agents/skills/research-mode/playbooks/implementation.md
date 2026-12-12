# 软件实现与基线复现

按[外部解析](../external.md)使用原版 pstack。完整功能或调试任务读 `poteto-mode/SKILL.md` 并选其对应手册。问现有实现读 `how/SKILL.md`，追查决策读 `why/SKILL.md`，系统讲解读 `teach/SKILL.md`。设计接口读 `architect/SKILL.md`，补行为测试读 `tdd/SKILL.md`，追踪改动影响读 `blast-radius/SKILL.md`。评测代码高风险且能安排独立审查时才用 `interrogate/SKILL.md`。缺少外部环境就以项目已有构建和测试给出局部结果。

复现先核对原文设置、代码版本、权重和数据划分，读[可比性](../principles/fairness.md)。同一小输入上用原实现或朴素解法做差分。报告复现值、容差、环境和偏差来源。基线不成立时先定位偏差，不宣称新方法胜出。新训练另走[运行](run.md)。
