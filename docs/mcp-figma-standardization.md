# MCP + Figma 规范化落地说明

## 1. 目标
将历史 `MCPserver/` 升级为可维护、可治理、可审计的标准服务，纳入 AI DevOps 蓝图工程。

## 2. 目录落位
- 正式服务目录：`services/mcp-figma-codegen/`
- 历史目录：`MCPserver/`（仅保留兼容与迁移说明）

## 3. 规范化动作
1. 结构规范：`config/`、`scripts/`、`docs/` 分层。
2. 配置规范：敏感信息通过 `.env` 注入，仓库仅保留 `.env.example`。
3. 运行规范：统一 `scripts/start.ps1` 启动。
4. 治理规范：高风险动作审批，调用链接入审计。

## 4. 与蓝图的映射
- 业务流：需求 -> 设计资产提取 -> 代码生成/评审
- 数据流：Figma节点与导出资源进入知识与评测资产
- 控制流：通过 CI Gate + 审批流控制发布风险

## 5. 上线前检查
- 使用 `services/mcp-figma-codegen/docs/landing-checklist.md`
- 验证 token、审计、降级路径、异常观测均有效

## 6. 常见问题
- Token 失效：统一在服务层返回清晰错误，避免 Agent 重试风暴。
- 网络超时：建议在编排层设置幂等重试与限流。
- 资源命名不一致：在生成流程中加命名规范映射。
