# 科研协作模板

把一个研究问题交给 Agent，留下同学可以接手的论文、证据和复核方法。支持数学推导、算法实现和实证研究。

[从模板创建仓库](https://github.com/toRolex/research-template/generate) · [十二章使用指南](docs/guide/README.md) · [仓库和研究模式架构](docs/architecture.md) · [pstack 逐项审计](docs/pstack-audit.md)

## 当前课题

**示例问题**　总通过数更高，能推出覆盖了另一种方法通过的每个任务吗？

**材料与授权**　只使用 [EX-01 合成观测](evidence/EX-01.csv)。不发起训练、付费调用或投稿。换题时把这里替换为本课题的目标、材料和实际授权。

## 记住三个入口

在课题仓库根打开新会话。在 Codex 输入 `$` 并选中技能，再输入任务。若客户端没有列出技能，按[首次使用](docs/guide/01-setup.md)直接指定文件。下面三条请求可以单独使用。

```text
$setup-research 只读检查环境，告诉我哪些依赖已就绪，哪些需要安装。
$research-help 第三位同学怎么独立复核表 1？给我一条可发送的请求和出处。
$research-mode 用已有材料回答当前问题，给出反例或证据缺口，交付可复算的论文初稿和 PDF。
```

[Setup](.agents/skills/setup-research/SKILL.md) 查环境。[Help](.agents/skills/research-help/SKILL.md) 只答疑。[Mode](.agents/skills/research-mode/SKILL.md) 根据意图读一份手册，再按需读专门能力和原则。内部能力仍可从文件目录找到。

## Not shipped here

**pstack** 提供工程能力。数学课题可选 **No More Math**。个人环境按[安装说明](docs/guide/01-setup.md)配置一次，模板不附带外部技能源码、模型账户、训练数据或调度服务。没有这些扩展也可直接复核样稿。

在仓库根运行 `make check`，查看 `build/main.pdf`。没有 TeX 时先用 `make verify`，或下载对应提交的 CI 产物 `manuscript`。EX-01 只验证样例，换题时请[建立自己的检查](docs/guide/07-verification.md)。
