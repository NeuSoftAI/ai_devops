# MCP Redmine Assistant Service

## 1. 定位
本服务是 `workitem-adapter-sdk` 的 `redmine` 参考适配器实现，用于工单查询、创建、更新、流转与评论协作。

## 2. 能力
- 查询工单与工单列表
- 创建工单
- 更新工单字段
- 添加评论
- 执行状态流转
- 查询项目信息
- 健康检查（`redmine_health_check`）

## 3. 启动
1. 复制 `.env.example` 为 `.env`
2. 填写 `REDMINE_BASE_URL` 与 `REDMINE_API_KEY`
3. 执行：`powershell -ExecutionPolicy Bypass -File scripts/start.ps1`

## 4. 产品化建议
- 业务编排层仅调用 SDK 契约，不直接依赖 Redmine API。
- 客户不用 Redmine 时，替换 provider adapter 即可。
- 高风险动作（批量更新、状态流转）建议绑定审批策略。

## 5. 测试与CI
- 单元测试目录：`tests/`
- 本地测试命令：`python -m pytest -q tests`
- CI模板：`platform/ci-gates/mcp-redmine-assistant-ci.template.yml`
- 适配器认证门禁：`platform/ci-gates/workitem-adapter-certification-gate.template.yml`
