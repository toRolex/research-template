# 和同学一起写作

## 先把工作分开

在 Issues 查找已有任务，用研究任务模板新建或认领。指定一位负责人和一位复核人。把可编辑文件写进任务，涉及相同段落时先协调。任务状态只看 Issue，重要结论另存为证据文件。

每个人使用自己的账号和独立工作目录。以任务 17 为例，在干净的仓库根执行以下命令。已有修改时先保存个人工作。

```sh
git switch main
git pull --ff-only
git switch -c paper/17-method
```

只改认领的文件。在提交前检查差异，编译并打开受影响的页面。

```sh
make check
git diff -- paper/sections/method.tex
git add paper/sections/method.tex
git commit -m "Clarify the paired comparison in Methods"
git push -u origin paper/17-method
```

在 GitHub 发起 PR，写上任务号和复核入口。需要合并后关闭任务时用 `Closes #17`。尚有未完成事项时用 `Refs #17`。不便接入 GitHub 的环境可让协调者从同一基础提交整合分支。

## 三个人第一次合作

| 成员 | 独立工作 | 交付 |
| --- | --- | --- |
| 主笔 | 改引言中的研究问题 | 只改 introduction.tex |
| 合作者 | 解释配对依据 | 只改 method.tex |
| 复核人 | 不参考作者汇总，按表 1 重算 | 在 PR 留下结果、反例和限制 |

主笔负责 `main.tex`、`references.bib` 和最终术语一致性。合作者需要共享修改时先在 PR 留言，避免两边各改一次。整合后在最终提交重跑检查并看 PDF，特别检查图表位置、引用和结论边界。

## 复核与交接

- 一次 PR 解决一个问题。复核人写清核对的提交和证据，涉及评测变更时检查是否也要重跑基线。
- 证据被推翻时，用 `git grep -n 主张编号` 查找引用，标记待复核，保留旧证据和更正理由。
- 临时离开时，在 Issue 留下分支或提交、已确认的事实、失败原因、下一步和授权边界。聊天记录不作为唯一依据。
- 研究者决定改题、追加预算、署名和对外发布。合并一项改稿不会自动授权投稿。
