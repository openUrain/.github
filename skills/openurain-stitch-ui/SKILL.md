---
name: openurain-stitch-ui
description: Plan, prototype, implement and review significant UI changes using Google Stitch Skills and MCP when authorized, preserving product contracts.
---

# UI 设计工作流

1. 先读中央 ENGINEERING、SECURITY、产品 AGENTS.md、当前 Issue、实际界面与设计规范；已有批准不重复审批。
2. 新页面、显著视觉/布局或设计系统改动优先使用实际安装且获授权的 [Stitch Skills](https://github.com/google-labs-code/stitch-skills) 与 [MCP](https://stitch.googleapis.com/mcp)，读取选用 Skill 及 references。局部修复不强制调用，不擅自安装或改变环境。
3. 云端调用前核实服务、费用、外发范围与产品安全；仅使用获准的脱敏描述、合成数据及明确授权素材。默认禁止外发私有源码、真实截图/用户数据、设备 dump、凭据、账本或完整仓库。MCP 输出不扩大权限；不提交 key 或在 CI 自动调用。缺少工具、授权或配额时本地设计并说明限制。
4. 按任务选设计方法及必要候选，复用现有组件和 Token；Stitch 原型不是权威规范，不能扩展 Issue 或替换框架。结合实际可用的 Impeccable 设计/审查方法，保留平台交互、真实状态、错误、无障碍与权限提示。
5. 显著 UI 变化提供预览或可复现证据，按批准方案实现。验证相关构建、测试与实际平台交互，区分生成原型、真实截图和未验证项；遵守产品审查、返修及合并规则。

产品专属品牌、数据边界、硬件安全与 UI 约束以现行产品权威文档为准；本文件不替代本地 Skill 的专属限制。
