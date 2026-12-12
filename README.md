# 科研协作模板

用 **Use this template** 创建私有课题仓库，在仓库根目录开启 Agent 会话。[使用指南](docs/guide/README.md) 和三个入口随仓库提供。

## 当前课题

**示例问题**　一个方法通过的任务更多，就一定覆盖另一个方法通过的所有任务吗？

**材料与限制**　仅用 [EX-01 合成观测](evidence/EX-01.csv)，不调用模型做新实验。换题时把这里改为本课题的材料位置、权限与预算。

## 第一次尝试

```text
$setup-research 检查这份仓库在本机能否复核和编译。
$research-help 我能改论文的哪部分？怎样和同学一起复核表 1？
$research-mode 用已有证据回答当前课题，核对反例，交付一页带出处的论文初稿和 PDF。
```

每行是一条独立请求。看[第一次使用](docs/guide/01-setup.md)了解客户端、协作与换题。也可直接运行 `make check`，打开 `build/main.pdf` 或下载 CI 产物 `manuscript`。
