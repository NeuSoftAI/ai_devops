# developer-portal-backend

职责：
- 提供统一开发者入口（能力目录、接入向导、认证状态）
- 展示评测结果、门禁状态、适配器认证状态
- 提供模板与最佳实践入口

最小接口：
- `GET /v1/catalog/capabilities`
- `GET /v1/catalog/adapters`
- `GET /v1/status/certifications`
- `GET /v1/status/gates`
- `GET /health`
