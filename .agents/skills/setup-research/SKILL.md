---
name: setup-research
description: 检查研究环境、提示外部依赖、初始化或接手课题。
disable-model-invocation: true
---

# 准备课题

读[安装与配置](../../../docs/guide/01-setup.md)和项目首页。先确认当前要检查、初始化还是接手。只读请求不构建、不改文件。

**Not shipped here**。对照[外部依赖](../research-mode/external.md)检查本次会话能访问的 pstack。先定位 `poteto-mode/SKILL.md`、`setup-pstack/SKILL.md` 和当前任务实际需要的叶文件。数学任务还查 No More Math。说明已找到的来源、缺失项、适合当前客户端的用户级安装方式和重开会话后的验证方法。仅提醒，安装和模型配置由用户决定，不把包拷入项目。

检查已有数据、代码、稿源、CI 和预算。工具不在 PATH 时查项目环境说明。区分当前会话不可用与已确认缺失。先检查命令副作用，在允许的范围内复核可信样例。示例通过不能证明新课题就绪。

- 明确要求新建或换题时读[课题初始化](../research-mode/playbooks/start.md)。重入时只补缺项。
- 已有研究按[接手](../research-mode/playbooks/handoff.md)核实。识别未覆盖的核心主张，提示用研究模式[建立或维护验证](../research-mode/playbooks/verify.md)。已有可用检查就复用。没有请求不改检查。
- 报告已验证、尚缺和一条下一步可直接发送的请求。不要重复追问已给出的授权。
