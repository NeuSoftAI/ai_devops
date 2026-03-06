# eval-service

职责：
- 离线回放评测
- 指标计算与阈值判断
- 评测报告输出

最小接口：
- `POST /v1/evals/run`
- `GET /v1/evals/{id}`
- `GET /health`
