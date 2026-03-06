# policy-center

职责：
- 集中管理风险策略、审批策略、成本策略
- 提供策略查询、策略发布、策略回滚能力
- 为 CI Gate 与 Agent 编排提供统一判定接口

最小接口：
- `GET /v1/policies/{domain}`
- `POST /v1/policies/{domain}/publish`
- `POST /v1/policies/{domain}/rollback`
- `POST /v1/policies/evaluate`
- `GET /health`

核心指标：
- policy_eval_latency_ms
- policy_eval_error_total
- policy_rollback_total
