# 治理规则接入与同步（GOV-03）

## 结构与版本

中央权威源为 openUrain/.github 的 governance/。v1 只同步 CORE、ENGINEERING、SECURITY、DELIVERY、EXCEPTIONS 五个 Markdown 文件，不包含 Roadmap、历史审计、中央 AGENTS.md 或产品规则。

产品仓库提交以下文件：

```text
AGENTS.md                 # 项目维护，不由脚本覆盖
governance.lock           # JSON：schema、中央仓库、40 位 commit SHA、逐文件 SHA-256
.governance/
  CORE.md
  ENGINEERING.md
  SECURITY.md
  DELIVERY.md
  EXCEPTIONS.md
```

快照保留源 Git blob 的 UTF-8/LF 字节。接入 PR 应将以下条目合并到产品现有 .gitattributes（不要覆盖其他条目），避免 Windows 自动换行改变校验值：

```gitattributes
/.governance/*.md text eol=lf
/governance.lock text eol=lf
```

## 工具与使用

要求 Python 3.12+（Windows junction 检查依赖该版本）及 Git 2.47+。由维护者准备可信、完整的中央 Git 检出（非 partial clone），审查选定的中央已合并 commit。不要把未知本地仓库当作可信源。工具不主动 clone、fetch、访问远端 main、执行源文档内容、提交、推送或合并；源必须包含所需 Git 对象。使用独立产品任务分支与干净工作区，不并发修改受管理目录。

以下命令在已验收的中央仓库检出目录执行；将 PRODUCT 和 APPROVED_SHA 替换为产品根目录及获批的完整 40 位小写 SHA。

```sh
python scripts/governance_sync.py sync --source . --target PRODUCT --commit APPROVED_SHA
python scripts/governance_sync.py check --target PRODUCT --source . --commit APPROVED_SHA
```

首次 sync 生成快照及锁；已有快照时先核对旧锁与可信源，若缺失、漂移或碰到非受管理目录则拒绝覆盖。更新和回滚使用同一命令指定新/旧获批 SHA；本地中央检出须同时包含旧与目标版本。不会改写 AGENTS.md。人工核对差异、产品安全契约、冲突及授权后，通过产品 PR 验收并提交快照、锁和入口。禁止仅凭中央更新自动生效。

日常离线检查（脚本可从可信中央检出运行，也可在产品接入 PR 中固定其版本后本地使用）：

```sh
python scripts/governance_sync.py check --target PRODUCT
```

本检查验证清单、锁格式和文件哈希，不证明锁本身未被篡改或 commit 获 Owner 批准。若锁与文件同时被修改，离线哈希检查可能通过；接入、升级及回滚必须用可信中央源和获批的 SHA 执行第二条源校验命令。无需将远程访问放进 Agent 每次任务启动流程。工具不验证语义冲突，也不是权限强制门禁。

## 产品 AGENTS.md 接入段落（示例）

> 组织级规范版本由 governance.lock 固定。开始任务前读取 .governance/CORE.md，并按其索引查阅当前任务所需的规则。读取当前 Issue 和对应产品权威文档；本仓库现有专属规则及更严格安全限制继续有效。不得直接编辑生成快照；发现缺失、版本不符或冲突时，按 EXCEPTIONS 报告，未裁决的安全敏感操作停止。无需自行联网更新规则。

初次接入仅增加入口，不删除原有产品安全规则。GOV-05 完成细粒度迁移、正负例与权限验证后再缩短根 AGENTS.md；公共 Skill、模板和 CI 属于 GOV-04。示例不是自动注入或已执行的 Agent 规则。

## 故障与回滚

- 发现缺失、额外文件、哈希异常、链接路径或无法读取旧 commit：停止，不用覆盖绕过。检查 git status/diff，保留用户修改；在获得授权后从已批准产品提交恢复受管理文件或重新生成首次接入快照。不可删除无关目录。
- 单文件采用临时文件替换，锁最后写入；多文件更新并非事务。中断后必须重新检查并通过 Git 恢复到完整批准版本，禁止使用部分状态。
- 该工具面向受信任的本地工作区，不防御恶意并发文件系统操作或全部特殊挂载/重解析点。对不可信目录不运行同步。人工核对语义冲突，不自动选择更宽松规则。

## 验证

在中央仓库根目录执行：

```sh
python -m unittest discover -s scripts -p 'test_governance_sync.py' -v
```

隔离临时 Git 仓库覆盖首次生成、重复运行、离线自检、保留产品 AGENTS、升级/回滚、缺失、额外文件、直接篡改、锁与文件共同篡改（源校验拒绝）、版本不符、非受管理目录、符号链接、硬链接不被覆盖、源缺失文件等场景。实际 Linux / Python 3.13.5 / Git 2.47.3 本地运行 11 项通过；Windows junction、实际产品接入、GitHub CI、真实 Agent 加载和模型 Evals 尚未验证。中央工具 PR 合并后再开展产品接入 PR，不将工具通过误报为组织级强制门禁。
