# 治理规则直接读取与产品接入（GOV-03）

组织规则唯一事实源：[openUrain/.github](https://github.com/openUrain/.github) 的 main 分支。每次新任务读取最新已合并规则，同一任务固定所读取的 commit。公共 Markdown 规范不复制到产品仓库，不维护额外锁文件、逐文件哈希、同步脚本或同步 PR。

## 产品接入

在各产品现有 AGENTS.md 中一次性增加以下入口，保留现行产品专属规则及安全约束。完成 GOV-05 验证后再收敛重复内容。

> 每次新任务开始前，通过 GitHub 工具、API 或可信 Git 检出确定 openUrain/.github 的 main 当前完整 commit SHA。读取该 commit 下的 governance/CORE.md，并按其索引读取当前任务所需的规范；后续读取中央规范均使用该 SHA。在 PR 中记录本次实际使用的治理 commit。中央规范与项目专属契约共同限定任务，冲突按 EXCEPTIONS 处理。无法确认最新规则或读取必需规范时，报告阻断；离线使用已知版本须经 Owner 明确批准。不得静默使用旧规则。

## 执行方法

优先使用 Agent 环境已有的 GitHub 读取能力。先解析中央 main 的完整 commit SHA，再使用该 SHA 作为文件读取 ref。只读取 CORE 及任务需要的文档；不自动加载 Roadmap、审计报告或全部 Skills。

也可以使用现有 Git 客户端，在独立、可信的中央仓库检出中执行：

```sh
git fetch origin main
git rev-parse FETCH_HEAD
git show <SHA>:governance/CORE.md
```

将 <SHA> 替换为上一步得到的完整 commit SHA，且确认 origin 指向 https://github.com/openUrain/.github.git（或等价的可信 GitHub 远端）。按需读取同一 SHA 下的 ENGINEERING.md、SECURITY.md、DELIVERY.md、EXCEPTIONS.md。fetch 失败时不得继续使用残留 FETCH_HEAD。当次任务不再重复解析 main。

可通过 GitHub API 的 commits/main 获取当前 commit，再读取对应 commit 的 contents；不要使用可变化的 main URL 分别读取多份文件。无需安装额外工具、修改产品构建流程或引入运行时网络依赖。

## 变更与异常

中央规范通过 Owner 审查的 PR 更新；已接入的产品在下一任务自动读取新规则，无需逐产品改动。若新规则有问题，通过中央 PR 修订或回退。任务中途不自动换版；若 Owner 明确要求立即应用安全修订，应重新确认任务范围及受影响的变更。

网络、权限或文件读取失败时，如实报告；若 Owner 明确批准，方可使用可信本地 Git 对象中已知的完整版本，并注明离线及版本限制。规则冲突按 EXCEPTIONS 处理，不得放宽产品安全边界。文档读取不等于机械强制门禁。

## 验收

产品入口接入 PR 需验证：能从中央 main 获取当前 commit、以该 commit 读取 CORE 及任务所需文件、记录实际版本、保留产品专属约束；说明读取失败、冲突与离线处理。中央文档修订不代表各产品已经接入。真实 Agent 加载行为须在实际环境验收。

本方案经 Owner 确认替代 PR #10 的本地快照方案；原实现和测试记录保留在 Git 历史，不再作为现行接入方法。
