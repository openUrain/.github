# 组织规则接入（GOV-03）

唯一规则源：[openUrain/.github 的 main](https://github.com/openUrain/.github/tree/main/governance)。每次新任务开始前直接读取最新规则，按需读取相关规范。公共规则由中央维护，产品仅保留入口与专属规则。

## 产品入口

在产品现有 AGENTS.md 顶部一次性增加以下段落，保留产品专属约束；重复内容待 GOV-05 收敛。

> 每次新任务开始前，读取 [openUrain 组织核心规则](https://github.com/openUrain/.github/blob/main/governance/CORE.md)，按其索引从中央 main 读取任务所需规范。中央规则与产品专属契约共同限定任务；冲突按 EXCEPTIONS 处理。读取必需规则失败时报告阻断，离线例外须经 Owner 明确批准，不静默使用旧规则。

## 执行与验收

- 使用现有 GitHub 工具、API 或网页直接读取 main 下的 CORE.md 及其相关规范，无需额外安装工具。
- 中央变更由 Owner 审查合并，下一次任务直接读取新内容。无需复制公共 Markdown、检出或记录治理 SHA、生成锁文件、快照或逐仓库同步 PR。
- 不重复读取无关文档；若已知规则在任务中发生变化并影响安全或授权，停止受影响操作并按 EXCEPTIONS 处理。
- 接入时验证实际读取能力、失败及冲突处理，确认现行产品安全约束保留。真实 Agent 新任务加载行为须在实际环境验收；文档入口不等于机械门禁。
