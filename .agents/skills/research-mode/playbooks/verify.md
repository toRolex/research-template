# 选择验证对象

先识别要证明的对象。只读请求可以检查已有材料。新增或修改检查需要写入授权。已有入口可用时，直接从原始证据执行最低成本的授权检查，报告覆盖和未覆盖的主张。

- **软件功能**。按[外部解析](../external.md)读取 pstack 的 `create-verification-skill` 或 `maintain-verification-skill`。代码不变量选 `create-formal-verification-skill` 或 `maintain-formal-verification-skill`。
- **数学证书或定理**。走[数学路径](theory.md)，核对代码实际形式化的题面。
- **论文指标、对照结论与图表**。缺复算方法时读[创建研究验证](../../create-research-verification/SKILL.md)。输入、实现或协议改变时读[维护研究验证](../../maintain-research-verification/SKILL.md)。只查影响范围读[证据追踪](../../evidence-impact/SKILL.md)。
- **引用**。核查[原始文献](../../research-literature/SKILL.md)。

跨类型结论分别列验收结果。只在软件工具存在时检查其行为，不为纯论文造软件验证入口。
