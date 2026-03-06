# MCP + Redmine 规范化落地说明

## 1. 目标
把 Redmine 助手做成可替换适配器，不绑定单一客户系统。

## 2. 工程落位
- SDK：`sdk/workitem-adapter-sdk/`
- Redmine参考适配器：`services/mcp-redmine-assistant/`
- 认证模板：`sdk/workitem-adapter-sdk/certification/`
- 评测模板：`evaluations/workitem-adapter-certification/`
- CI门禁：`platform/ci-gates/workitem-adapter-certification-gate.template.yml`

## 3. 可替换策略
- 若客户使用 Jira/禅道/自研工单平台，仅新增 provider adapter。
- 平台层与 Agent 编排保持接口不变。

## 4. 风险提示
- 工单系统权限过大可能引发误操作。
- 建议默认只读，高风险写操作强制审批。
