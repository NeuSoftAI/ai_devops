# model-gateway

职责：
- 模型访问统一入口
- 多模型路由与降级
- 成本、速率、配额控制
- 调用审计埋点

最小接口：
- `POST /v1/chat/completions`
- `POST /v1/embeddings`
- `GET /health`
