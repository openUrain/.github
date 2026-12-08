# openUrain 公共 Skills

按任务读取对应 Skill 和必需 references，不预载整个目录。公共方法在此集中维护。产品现有已批准本地 Skill 与专属契约继续适用，待各产品接入与验证后再移除重复正文（GOV-05）。远程读取不等于宿主原生发现、脚本、Hook、Guard、MCP 或子 Agent 已安装/生效。

| Skill | 场景 | 上游 / 许可证 | 来源版本 |
| --- | --- | --- | --- |
| [ponytail](ponytail/SKILL.md) | 常规编码，默认 full；小修 lite，ultra 按明确需求 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) · [MIT](licenses/ponytail-MIT.txt) | 已有 vendored 版；准确上游提交未登记 |
| [stop-that-shit](stop-that-shit/SKILL.md) | 易扩范围、过度防御、change/review；Guard 须实际安装 | [lennney/stop-that-shit](https://github.com/lennney/stop-that-shit) · [MIT](licenses/stop-that-shit-MIT.txt) | 已有 vendored 版；准确上游提交未登记 |
| [impeccable](impeccable/README.md) | 统一 UI 设计、优化和审查；使用实际安装的官方 Skill | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) · Apache-2.0 | [skill-v4.13.2](https://github.com/pbakaus/impeccable/releases/tag/skill-v4.13.2)（稳定版） |
| [openurain-stitch-ui](openurain-stitch-ui/SKILL.md) | 重大 UI 变更；实际安装及授权后调用工具 | openUrain 自有工作流；外部 [Stitch Skills](https://github.com/google-labs-code/stitch-skills) / MCP 按安装许可使用 | 中央通用版，产品专属约束留在产品 |
| [code-review](code-review/SKILL.md) | 按需审查 Standards / Spec，不等同 Codex PR Review | [mattpocock/skills](https://github.com/mattpocock/skills) · [MIT](licenses/mattpocock-MIT.txt) | 已有 vendored 版；准确上游提交未登记 |
| [codebase-design](codebase-design/SKILL.md) | 模块接口、依赖与架构设计 | 同上 | 已有 vendored 版；准确上游提交未登记 |
| [diagnosing-bugs](diagnosing-bugs/SKILL.md) | 困难缺陷、性能诊断与失败反证 | 同上 | 已有 vendored 版；准确上游提交未登记 |
| [improve](improve/SKILL.md) | 明确授权的只读代码库审计与交接计划 | [shadcn/improve](https://github.com/shadcn/improve) · [MIT](licenses/improve-MIT.txt) | frontmatter 1.0.0；准确上游提交未登记 |

六个已有公共 Skill 的 12 个文件（含 references 和诊断脚本模板）来自 [Zibblu 已合并快照](https://github.com/openUrain/Zibblu/tree/4be707a579b058316daef635174d3d0c3bbde633/.agents/skills)，与 OpenHE 公共文件逐 blob 一致；另保留四份 MIT 许可证。已核对 Zibblu 中的原始 vendor 提交记录，但未发现六个 Skill 的确切上游提交；不冒称已核实，不自动追踪上游，后续升级前核实来源及许可。来源记录是第三方依赖维护信息，不要求 Agent 每次记录治理 SHA。

## 适用边界

- CORE、SECURITY、DELIVERY、产品契约与 Owner 授权优先。Ponytail 汇报格式与原生控件建议不得覆盖现行契约。
- Stop That Shit 未验证 Guard 时仅作指导，不假设宿主命令或 Hook 可用。
- Impeccable 是 Owner 选定的新统一 UI Skill；先读产品规范、Token 与所需官方 references。Stitch 负责重大 UI 原型，仍受服务、费用与外发授权约束。现有产品的 Always UI 引用在专项接入 PR 中替换，迁移前不叠加两套设计规则或删除产品安全限制。
- Matt Pocock Skill 中失效 setup 指令、缺失目录/术语、自动并发要求不作为强制操作；按实际项目和授权审查，不删真实安全测试。诊断脚本是模板，不自动执行；适配实际 shell，脱敏敏感记录。
- Improve 保持只读审计角色，不擅自发布 Issue、写代码、并发或执行脚本。获准的审计报告按任务和现行规则交付。
- 远程纯文档可直接读取；原生 Skill 调用、脚本、Guard、MCP 只使用实际安装且获批准的能力。缺失时按项目规则回退并披露，不新建同步器。
