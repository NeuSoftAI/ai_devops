# rag-service

职责：
- 知识入库（分片、去重、索引）
- 检索与引用追踪
- 知识新鲜度管理

最小接口：
- `POST /v1/index/documents`
- `POST /v1/retrieve`
- `GET /health`
