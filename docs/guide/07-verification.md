# 07　建立课题专属验证能力

接手论文表格时，先试一条正确和一条错误的结论。

**准备**　冻结输入、指标定义、稿件中的精确位置、预期的错误类型和允许的容差。

```text
$research-mode 从原始输入复算表 1。只在临时副本把 only Solo solves task C 改成 only Team solves task C，确认检查在结论对比处失败。再说明换成表 2 时该怎么建检查。
```

## 三种检查

示例的 `make verify` 先核对数据指纹，再运行 `evidence/EX-01.py`，把输出和论文结果段逐行比较。换题时把该目标改成新课题的检查，先在副本验证，再移除样例。`make paper` 只编译。`make check` 在本地执行两项。故障注入只在临时副本进行。若数据和稿件一起更改，由另一人核对输入来源与协议。

软件行为选 pstack 的 `create-verification-skill`，代码性质选 `create-formal-verification-skill`，已有检查用对应的 maintain 版本。数学证书或 Lean 定理按 No More Math 的能力分工。论文中的统计主张由[创建研究验证](../../.agents/skills/create-research-verification/SKILL.md)和[维护研究验证](../../.agents/skills/maintain-research-verification/SKILL.md)负责。

```text
$research-mode 给表 2 建独立检查，只在副本注入一个错误分母。数据更新后复查该表和摘要，列出不受影响的主张。不要重新训练。
```

**验收**　正确样例能通过。错误副本在对应主张处失败并显示差异。恢复后再次通过。数据变动时能追到摘要和正文。

**常见问题**　校验和不符只说明输入变了。需要专门验证分母时，应让错误内容通过文件格式检查再在数值断言处失败。

[指南目录](README.md) · [验证手册](../../.agents/skills/research-mode/playbooks/verify.md)
