# 数学命题与算法性质

先读[主张范围](../principles/claim.md)，核对题面和变动假设。按[外部解析](../external.md)调用 No More Math。完整数学任务读 `math-mode`。单项先找反例用 `falsify-first`，拆引理用 `blueprint`，审查既有证明用 `refute`，引理改变读 `lemma-blast-radius`。

计算见证与 Lean 定理分别选 `create-certificate-verifier`、`create-lean-verifier` 或对应的 `maintain-certificate-verifier`、`maintain-lean-verifier`。程序状态性质转[工程验证](verify.md)。工具缺失时只报告手工推导、有限反例和未闭合步骤，保留精确输入。

混合任务把假设转成[实现测试](implementation.md)的输入条件，并检查实现与数学对象是否相同。输出原命题、成立范围、反例或证明缺口，分开标注已运行的检查。
