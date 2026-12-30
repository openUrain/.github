# 自托管 CI 接入与维护

适用范围是经 Owner 批准的私有仓库和已审提交。沿用 [SECURITY](SECURITY.md)、[DELIVERY](DELIVERY.md) 和各产品更严格的规则。公开模板不含私有仓库清单、主机配置、身份或秘密。在中央仓库提交规范不会改变任何产品的调度或分支保护。

## 先按作业选环境

| 工作负载 | 执行边界 |
| --- | --- |
| 确认来源的编译、测试、静态检查、内部未签名打包 | 可在审批范围内手动选择 Linux 或 Windows |
| 临时数据库、模拟 API、浏览器测试 | 只用合成数据，进程和目录按任务隔离。只监听 Unix 套接字或回环，结束后验证已关闭 |
| 容器构建和集成 | 仅限经独立评估的 Linux 隔离环境。持久 Runner 不接触 Docker 管理套接字、管理员组、宿主挂载或特权容器 |
| PR、Fork、公开仓库、外部贡献和未批准的提交 | 保持托管或其他经批准的一次性隔离环境。禁止通过中间仓库、外部制品、引用或手动参数转交给持久 Runner |
| 正式签名、发布、生产、付费 Provider、高权限操作 | 保留批准的隔离环境及人工门禁。普通构建不得继承 secrets、OIDC 签发能力或业务配置 |
| macOS、iOS、真实硬件与交互式桌面 | 沿用产品要求的平台及设备，分别报告编译、模拟和实际验收 |

## 准入顺序

1. 核实私有属性、非 Fork、仓库数字 ID、发起人 ID 与登录名、触发分支、完整调用提交及依赖来源。检查构建脚本、锁文件、子模块、外部下载和可执行配置。任一项未经审查则停止接入。名称与标签仅用于路由。
2. 在专用客机用普通账户部署官方 Runner。验证从该账户可下载必需依赖，无法连接宿主管理面、其他客机、局域网或生产服务。阻断未批准的出口，验证重启后限制仍有效。先完成拒绝反证再登记。
3. 组织组 `openurain-local` 只选择批准的私有仓库，关闭公开访问，并将允许列表收窄为直接定义本地作业的**可复用工作流及其完整 40 位提交 SHA**。不能保持等效隔离时不接入。一个分支名、操作系统标签或作业里的 `if` 均不能代替组级授权。
4. 在管理员独占的准入配置中登记调用仓库与 ID、路径、分支、调用提交、可复用工作流 SHA、任务 ID、平台及工具版本。受保护的作业前置钩子核对事件与身份、平台、工作流和提交，清除上次工作区，设置本次批准的 `OU_CI_APPROVED_SHA` 和独立 HOME、TEMP、包缓存。校验失败时在检出之前拒绝。后置钩子清理检出、制品与缓存。异常中断后先检查残留再接单。
5. 首次批准前验证仓库不可调度，批准后用同一已审提交验证实际接单。另测身份、提交、自动事件、Fork、路径越界和工作区污染等拒绝情形。要同时核实组织组、真实作业编号、Runner 身份、步骤、收尾结果和 Billing 变化。

## 使用模板

从 [组织模板](../workflow-templates/ou-ci.yml) 创建私有仓库的 `.github/workflows/ou-ci.yml`。模板仅响应 `workflow_call`，填入真实的仓库名、数字 ID、发起人 ID 和登录名。核实调用路径和目标分支。分别提供 `.github/ci/verify-linux.sh` 和 `.github/ci/verify-windows.sh`，或将其换成经审核的固定命令。脚本应先校验工具版本，再按锁文件构建和执行全部适用检查。单平台项目同步收窄输入、矩阵、组与客机准入。

先提交可复用工作流，再把其提交 SHA 放入调用方。下面的片段用于合入现有 `ci.yml`，示例占位符在接入前必须全部替换。保留原有自动触发范围、权限、必要测试、作业名和依赖。已有并发规则应保留原作用范围，增加执行环境维度，避免手动任务取消 PR 检查。

```yaml
on:
  workflow_dispatch:
    inputs:
      execution:
        type: choice
        required: true
        default: hosted
        options: [hosted, local-linux, local-windows, local-both]

permissions:
  contents: read

concurrency:
  group: ci-${{ github.workflow }}-${{ github.ref }}-${{ inputs.execution || 'hosted' }}
  cancel-in-progress: true

jobs:
  local:
    if: >-
      github.event_name == 'workflow_dispatch' &&
      startsWith(inputs.execution, 'local-') &&
      github.event.repository.private && !github.event.repository.fork &&
      github.repository == 'openUrain/REPLACE_REPOSITORY' &&
      github.repository_id == 'REPLACE_REPOSITORY_ID' &&
      github.actor_id == 'REPLACE_ACTOR_ID' &&
      github.triggering_actor == 'REPLACE_ACTOR' &&
      github.ref == 'refs/heads/main'
    permissions:
      contents: read
    uses: openUrain/REPLACE_REPOSITORY/.github/workflows/ou-ci.yml@REPLACE_WITH_FULL_SHA
    with:
      execution: ${{ inputs.execution }}
```

只对原托管作业的新增手动分流使用 `github.event_name != 'workflow_dispatch' || !startsWith(inputs.execution, 'local-')`。存在其他条件时逐项审查组合后的语义。除新增手动分流外不得改变 PR、推送或必过检查。禁止传入命令、任意引用、URL、外部归档或业务凭据。

## 版本、证据与恢复

- 审核后用提交 SHA 固定 Actions 和可复用工作流。记录 Runner 发布版本与平台摘要、系统镜像、编译器、SDK、运行时、清单和锁文件。验证上游签名或官方哈希，只用受保护的工具目录。使用 [GitHub 官方发布](https://github.com/actions/runner/releases) 跟踪版本。关闭自动更新时按 [GitHub 的更新期](https://docs.github.com/en/actions/reference/runners/self-hosted-runners#runner-software-updates-on-self-hosted-runners) 提前升级。GitHub.com 当前规定新版本可用后 63 天内更新，关键安全修复可能要求立即升级。运行截止日期优先核对 GitHub 返回的 `runtime_deprecates_at`，空值表示暂未排期。
- 新提交、合入后的新 SHA、执行路径、构建脚本和平台变动均重新审查。确认空闲，备份非秘密配置，暂停服务，应用版本和准入清单，实测身份、网络拒绝、清理和真实构建后再推广。遇到校验异常保持离线。撤销接入时先停新调度，核对已分派任务，收窄组授权和本机准入，再经 PR 恢复工作流。禁止恢复到已知不安全版本。
- 同一台持久机只处理同一信任级别的代码。钩子无法隔离已取得同一系统用户权限的恶意程序。怀疑泄露时隔离客机、撤销登记、轮换受影响凭据并从可信介质重建。不得把含注册凭据的磁盘复制给另一台 Runner。
- 每个作业设置时限。排队时限单独管理。提交前确认服务与允许名单，排队后检查实际 Runner ID。两分钟仍未接单时检查在线状态、组授权、标签和版本。先确认原作业仍未分派并取消，等状态终结后才能按预算与授权选择 `hosted`。禁止自动计费回退、并行重复运行或用本地结果改写红色门禁。
- 默认不上传内部包。确需传递的合成制品逐项审查路径、来源、哈希、保留期和存储费用。禁止跨信任域复用工作目录、构建结果和可写缓存。记录最少必要的版本、运行链接、测试数、未验证边界及清理结果。区分 [Actions 计费](https://docs.github.com/en/billing/concepts/product-billing/github-actions) 的托管计算、存储及其他项目，账单延迟时复查。

参考 [Runner 组访问控制](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/manage-access)、[任务前后脚本](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/run-scripts) 与 [组织工作流模板](https://docs.github.com/en/actions/how-tos/reuse-automations/create-workflow-templates)。
