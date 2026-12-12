# 01　安装与配置

新同学第一次打开仓库，想知道能做什么。

**准备**　自己的账号、可信项目副本、客户端的技能目录。复算需要 Make、shasum、uv 和 Python 3.9+。编译英语样稿还需含 latexmk、BibTeX 与 geometry 的 TeX Live。

```text
$setup-research 只读盘点当前课题，告诉我 pstack 和数学工具哪些能用、哪些需安装。先不启动实验。
```

## Not shipped here

在桌面或服务器上打开课题仓库根目录。支持项目级 `.agents/skills/` 的 Codex 会话可直接使用三个入口。其他客户端若未发现本仓技能，可在聊天里要求“请从仓库根读 `.agents/skills/research-mode/SKILL.md` 并按它执行以下任务”。帮助和配置同理，保留目录关系即可。

**pstack 是工程依赖**。第一次使用时，Setup 会提示你把它安装在个人环境。优先安装[官方包](https://github.com/cursor/plugins/tree/main/pstack)，避免逐个漏掉间接依赖。已配置的成员不需要每开一个课题都装一份。

| 环境 | 由使用者操作 |
| --- | --- |
| Cursor | 在聊天中用 `/add-plugin pstack`，再用 `/setup-pstack` 选择角色与预算 |
| Claude Code | 依次用 `/plugin marketplace add cursor/plugins`、`/plugin install pstack@cursor-plugins` 和 `/pstack:setup-pstack` |
| Codex | 可用 [跨客户端适配版](https://github.com/toRolex/pstack) 的 `npx skills add toRolex/pstack -g -a codex`，选择个人范围所需能力，重开会话后检查 `$setup-pstack`。这是适配仓，不是官方插件包 |
| 数学课题 | 按 [No More Math](https://github.com/toRolex/no-more-math) 的说明选装。Codex 用户可用 `npx skills add toRolex/no-more-math -g -a codex`。Lean、Lake 或求解器按具体任务配置 |

Cursor 的部分工程手册还会引用 `cursor-team-kit` 的 `deslop`、`control-cli` 或 `control-ui`。仅在对应工作需要时检查该插件。缺少工具时报告未完成的检查。

确认来源、客户端和范围后再执行安装命令。要精简时，问题澄清先查 `sharpen` 与 `reframe`，代码查 `poteto-mode` 及其引用，测速查 `benchmark-checklist`，验证查创建和维护配对，写作查 `technical-writing` 与 `unslop`。只装一个入口未必包含它调用的其他技能。参考[逐项依赖判断](../pstack-audit.md)。

新会话中让 Setup 报出每项依赖实际读取的文件。不要将自动发现列表里缺席等同于未安装。只有目录、没有可读正文时也不能报告已用。模板不会自动安装、改个人模型配置或要求所有成员使用同一个模型。

**验收**　区分已加载、可读取、未找到和未实测。重开会话后能找到所需入口，只有用户要求检查时才运行相应命令。

**常见问题**　工具不在 PATH 时先检查项目指定环境。缺 TeX 可以先做复算，或查看相同提交的 CI 产物。

[指南目录](README.md) · [接手入口](../../.agents/skills/setup-research/SKILL.md)
