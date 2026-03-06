# MCP Figma Codegen Service

## 1. 定位
本服务是“需求到代码”链路中的设计资产入口，作为 Design Adapter SDK 的 `figma` 参考适配器实现，负责通过 MCP 封装 Figma API，为代码生成与资源提取提供标准工具能力。

## 2. 已规范化内容
- 目录标准化：接入 `services/mcp-figma-codegen`
- 配置标准化：`config/` + `.env.example`
- 运行标准化：`scripts/start.ps1`
- 治理标准化：避免硬编码 host，统一走环境变量

## 3. 启动方式
- 进入服务目录后执行：
  - `powershell -ExecutionPolicy Bypass -File scripts/start.ps1`

## 4. 对外能力
- 获取 Figma 文件/节点/图片
- 提取 file key、node id
- 获取架构 Prompt 与系统 Prompt
- 拉取图片原始内容（SVG 或 Base64）

## 5. 接入建议
- 在 Agent 编排中将其注册为“设计资产工具层”
- 在多客户场景中优先通过 SDK 接口调用，避免业务逻辑直接耦合 Figma
- 高风险写操作保持人工审批
- 所有调用写入审计服务（audit-service）
