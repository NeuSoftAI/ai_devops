# MCPserver 迁移说明

源目录：`MCPserver/`
目标目录：`services/mcp-figma-codegen/`

## 变更点
1. 将配置文件迁移到 `config/`，避免与代码混放。
2. 去除服务地址硬编码，改为 `MCP_HOST/MCP_PORT` 环境变量。
3. 引入 `.env.example` 和统一启动脚本 `scripts/start.ps1`。
4. 形成服务化 README 与落地检查清单，纳入项目治理体系。

## 兼容性
- 工具接口名称保持不变，可平滑替换原 MCP 配置。
