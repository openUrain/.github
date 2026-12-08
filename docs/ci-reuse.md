# 公共 CI 复用（GOV-04C）

仅提取多个产品已经存在、语义一致的检查。产品保留现有 workflow、job 名称、事件、paths、runner、并发、timeout、权限、Node/Rust 安装与工具链、专属安全测试和发布策略。

## npm 前端检查

中央 Composite Action：`.github/actions/npm-frontend/action.yml`。调用者已检出目标代码并设置 Node，按实际已有 npm 脚本选择：

- `build`：`npm ci` → `npm run build`。
- `full`：`npm ci` → `npm run typecheck` → `npm run build` → `npm test`。
- 其他 profile 拒绝执行；任一步失败立即失败，不继续后续命令。

在现有 job 的相应位置调用，示例（占位 ref 必须替换为已审查、合并的中央 action 完整提交 SHA；目录与 profile 按实际产品配置）：

```yaml
- name: Frontend checks
  uses: openUrain/.github/.github/actions/npm-frontend@<approved-action-commit>
  with:
    working-directory: apps/frontend
    profile: full
```

这属于可执行 CI 依赖，而非治理 Markdown。仅在采用或升级该 action 时更新引用，不要求每次任务读取/记录治理 SHA，不随普通文档更新同步产品。无额外 runner、安装器或自动同步机制。Action 不接受任意 shell 命令，不负责 checkout、setup-node、缓存、权限、secrets 或 artifact；npm 生命周期脚本依照调用者原有信任边界执行。采用前确认 GitHub Actions 策略允许该 action，保持现有最小权限，不在有生产凭据的任务中运行不可信 PR。

## 迁移与验收

- 优先以 Zibblu 独立前端 job 的 build profile 试点，保留原 job 标识、runner、事件、权限、Node 安装与其他验证。对原先使用不同 shell 或组合检查的 job，不机械替换。
- 含 typecheck/build/test 的综合 job 可以在相同 shell、目录和执行顺序经验证后使用 full profile；保留其余测试和安装逻辑。
- 各产品的 Rust、数据库、硬件、账本、容器、安装包等检查职责不同；当前不新增泛化 Rust 或 Security workflow，不搬迁专属 CI，不削弱安全门禁。后续只有出现真实共性才提取。
- 产品接入时核对替换前后命令、工作目录、失败传播、权限、触发范围及 required checks 名称；实际 GitHub Actions 验收前保留原检查。不得把本地夹具验证当作真实 runner 成功。
- 现有分支保护查询返回权限错误，不能断言已配置或未配置必过检查；Owner 在 GitHub 界面核对实际设置。公共仓库不登记私有产品的内部路径、配置或业务测试明细。
- 本轮只提交中央 action，产品接入另行 PR；不修改仓库设置、不自动合并、不新增付费执行。

## 本地验证

使用 Linux Bash、Node 22.16.0 / npm 10.9.2，解析 action YAML 并执行其中真实 run 内容；隔离、无依赖 npm 夹具，禁用联网。build/full 的执行顺序正确；非法 profile、安装失败、typecheck 失败、build 失败、test 失败均非零退出且未运行后续步骤，共 7 项通过。GitHub Actions runner、Windows Git Bash 以及产品完整测试仍待验证。
