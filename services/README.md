# Services

本目录承载平台后端服务实现：
- model-gateway（模型网关）
- rag-service（知识检索）
- eval-service（评测服务）
- audit-service（审计服务）
- mcp-figma-codegen（MCP+Figma 设计资产与代码生成支撑）
- policy-center（策略与权限中心）
- release-risk-engine（发布风险引擎）
- ops-insight-service（运行洞察与AIOps建议）
- developer-portal-backend（开发者门户后端）
- data-management-service（数据管理服务）
- mcp-redmine-assistant（MCP+Redmine 工单助手参考适配器）

建议每个服务子目录包含：
- API定义
- 配置说明
- 运行与健康检查
- 监控指标说明

新增服务说明：
- `mcp-figma-codegen` 已从历史目录 `MCPserver/` 规范化迁移。
- 标准入口：`services/mcp-figma-codegen/README.md`
- 迁移说明：`services/mcp-figma-codegen/MIGRATION.md`
