# Impeccable · 统一 UI Skill

官方来源：[pbakaus/impeccable](https://github.com/pbakaus/impeccable) · [Apache-2.0 LICENSE](https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/LICENSE)。

Owner 选择 Impeccable 替代 Always UI。当前建议采用已核对的最新稳定 Skill 发布 [skill-v4.13.2](https://github.com/pbakaus/impeccable/releases/tag/skill-v4.13.2)（2026-12-03）；截至 2026-12-08，skill-v4.13.4 是预发布，不作为默认稳定依赖。后续由 Owner 批准升级，不自动下载安装最新预发布。

- [官方 Skill 入口（v4.13.2）](https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/.agents/skills/impeccable/SKILL.md)
- [官方安装说明](https://impeccable.style/)；使用宿主适配的完整官方包及 references，不复制不完整的 SKILL.md 或自造安装器。
- 实际已安装且获准使用时，依任务读取对应 playbook：shape、distill、layout、clarify、polish、critique、audit 等。应用界面通常采用 Operate 模式；官网可采用 Persuade，文档可采用 Read，按实际用途判断。
- 保留产品现行设计系统、Token、原生交互、功能和安全契约。不得因 Skill 自动改写产品规范、重建 DESIGN.md、并发调用 Agent、启动浏览器服务或外发内容；仅在当前任务授权范围内使用实际可用能力。
- 最新 Skill 含本地 launcher、引擎及配套 references。中央仅管理来源和调用入口，不能把远程 Markdown 当作完整安装。若 launcher 可能触发二进制下载或 hooks 安装，先核实环境及授权；不可用时直接读现有产品设计文档及适用官方 references，说明限制。
- critique / audit 作为只读审查时不修改产品；重大设计原型仍按中央 Stitch 工作流办理。不得假称安装、截图、detector 或真实平台验证已通过。

产品原 Always UI 规则、文件及引用待 GOV-04D 一次性迁移并验证；迁移前保留原有效产品约束，不同时执行两套 UI 方法。本入口不要求 Agent 每次记录治理 SHA，也不新增同步器。
