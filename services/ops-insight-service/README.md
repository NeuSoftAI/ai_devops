# ops-insight-service

职责：
- 统一运行态信号（日志、指标、链路、告警）
- 提供告警降噪与根因定位建议
- 输出 Runbook 推荐动作（默认建议模式）

最小接口：
- `POST /v1/ops/anomaly/detect`
- `POST /v1/ops/rca/suggest`
- `POST /v1/ops/runbook/recommend`
- `GET /health`

核心指标：
- anomaly_precision
- rca_hit_rate
- runbook_accept_rate
