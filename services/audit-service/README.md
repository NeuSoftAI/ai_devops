# audit-service

职责：
- 记录输入、上下文、工具调用、输出
- 记录审批与发布决策
- 提供追溯查询

最小接口：
- `POST /v1/audit/events`
- `GET /v1/audit/query`
- `GET /health`
