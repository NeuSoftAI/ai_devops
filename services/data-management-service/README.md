# data-management-service

职责：
- 管理数据分层（raw/curated/feature/knowledge）
- 提供血缘、质量评分、生命周期治理
- 提供脱敏与合规检查能力

最小接口：
- `POST /v1/data/ingest`
- `POST /v1/data/quality/check`
- `GET /v1/data/lineage/{assetId}`
- `POST /v1/data/retention/apply`
- `GET /health`
