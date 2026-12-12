---
name: maintain-research-verification
description: 输入、方法、指标或正文变化后维护现有检查并确认失效范围。
disable-model-invocation: true
---

# 维护验证

先按[影响追踪](../evidence-impact/SKILL.md)找变化前最后通过的版本和受影响对象。复现旧判定并记录当前失败。区分三类原因。

- 输入或协议有意改变。保留旧版，单独标记新口径。新结果与基线使用相同定义后再比较。
- 检查器与真实定义不符。引用协议原文说明差异，只在授权范围内修验证器，重做[正反校准](../create-research-verification/SKILL.md)。
- 实际结果已推翻旧论断。报告反例，标出需要修改的位置。不能调宽容差或重新生成期望值让旧话通过。

按依赖重放允许的低成本检查，涉及新算力时读[授权边界](../research-mode/principles/scope.md)。报告复核后仍成立、已失效和未能验证的对象，列明证据和版本。无关项目不重跑。
