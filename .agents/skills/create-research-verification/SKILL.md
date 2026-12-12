---
name: create-research-verification
description: 从论文主张与冻结输入建立可重放检查，校准正确与合理错误两种情况。
disable-model-invocation: true
---

按协议核对样本键、缺失和重复，固定失败口径、分母、方向和容差。从冻结输入[独立复算](../research-mode/principles/independence.md)，核对稿件原句。缺输入就报缺口。失败定位原句、预期和实测，返回非零。

先跑正例。只在副本改一处合法数值或配对，确认在目标断言处失败，恢复后重跑。按授权接入已有验证入口。
