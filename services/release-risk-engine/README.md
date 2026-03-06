# release-risk-engine

职责：
- 汇总代码变更、测试结果、历史事故、运行指标
- 计算发布风险评分与风险分级
- 输出发布建议（自动/审批/阻断）

最小接口：
- `POST /v1/risk/score`
- `POST /v1/risk/decision`
- `GET /v1/risk/models`
- `GET /health`

核心指标：
- risk_score_latency_ms
- high_risk_detection_rate
- false_positive_rate
