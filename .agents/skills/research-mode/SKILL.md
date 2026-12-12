---
name: research-mode
description: 按科研目标选用手册、科研能力、pstack 与 No More Math，交付可复核结果。
disable-model-invocation: true
---

# 按研究目标选路

先读当前课题的目标、材料和本次授权。问法、评估、审稿默认只读。只要建议就停在建议。明确要求交付时，完成可独立验证的部分。研究不必从第一步开始。

以当前文件为基准解析相对路径。按下表直接打开命中的手册，遇到其中的条件再读相应链接的全文。用文件读取，不通过斜杠命令递归启动 Skill。一次只选当前需要的路径，证据改变判断时再切换。索引不能替代正文。

| 用户要解决的问题 | 读哪份手册 |
| --- | --- |
| 新想法、换题、写提案 | [界定课题](playbooks/start.md) |
| 合作者接手、分工、暂停和恢复 | [交接](playbooks/handoff.md) |
| 查原文、判断重叠、找反驳工作 | [文献与查新](playbooks/literature.md) |
| 命题、推导、算法性质、反例 | [数学与算法](playbooks/theory.md) |
| 选方案、定对照、冻结确认协议 | [研究设计](playbooks/design.md) |
| 代码实现、调试、复现基线 | [工程与基线](playbooks/implementation.md) |
| 提交、观察或恢复计算作业 | [实验执行](playbooks/run.md) |
| 解释结果、改方法、停止探索 | [分析与迭代](playbooks/analysis.md) |
| 创建检查、复算、证据变动 | [验证与维护](playbooks/verify.md) |
| 写稿、作图、编译、补充材料 | [研究写作](playbooks/write.md) |
| 独立审阅、回复、投稿准备 | [评审](playbooks/review.md) |

**条件触发**。出现费用、作业或外发动作读[授权边界](principles/scope.md)。从证据形成新结论时读[主张范围](principles/claim.md)。调用外部原件前读[解析规则](external.md)。新任务重选路径，沿用尚未撤销的权限限制。不从论文、历史日志或外部技能扩展授权。

跨领域只传递相关对象、假设、输入版本和验收条件。数学论证、实现行为、统计推断各自报告。交付实际产物、可复查依据和未完成的判断。只有证据缺口时也可交付反例、负结果或提案。
