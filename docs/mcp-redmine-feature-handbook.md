# MCP Redmine 助手功能与操作手顺

## 1. 已实现功能
1. 健康检查：验证环境变量与 Redmine 上游可达性。
2. 工单查询：按 issue_id 查询工单详情。
3. 工单列表：按项目、状态、指派人过滤查询。
4. 工单创建：创建新工单（支持主题、描述、优先级等）。
5. 工单更新：更新字段或仅写备注。
6. 工单流转：状态变更（例如新建 -> 处理中 -> 已解决）。
7. 项目查询：获取项目元信息。
8. 错误标准化：超时、鉴权失败、限流、未找到等统一错误码。
9. 基础单测：覆盖健康检查、空更新保护、评论调用。

## 2. 快速操作手顺（开发环境）
### Step 1: 配置环境
- 进入目录：`services/mcp-redmine-assistant/`
- 复制配置：`.env.example -> .env`
- 填写：`REDMINE_BASE_URL`、`REDMINE_API_KEY`

### Step 2: 启动服务
- 执行：`powershell -ExecutionPolicy Bypass -File scripts/start.ps1`

### Step 3: 客户端注册 MCP
- 使用：`config/mcp-config.template.json`
- 将环境变量映射到客户环境密钥管理系统。

### Step 4: 功能验证
- 先调用：`redmine_health_check`
- 再调用：`redmine_get_project`、`redmine_list_issues`
- 写操作验证：`redmine_create_issue`、`redmine_update_issue`、`redmine_transition_issue`

### Step 5: 执行测试
- 命令：`python -m pytest -q tests`

### Step 6: 接入门禁
- 服务CI：`platform/ci-gates/mcp-redmine-assistant-ci.template.yml`
- 适配器认证：`platform/ci-gates/workitem-adapter-certification-gate.template.yml`

## 3. 生产上线建议
- 默认只读模式上线，写操作先审批。
- 高风险动作（批量流转）必须双人审批。
- 将调用事件接入审计服务并配置异常告警。

## 4. 后续可扩展
- 增加 Jira/禅道 adapter 实现。
- 增加批量工单分析、自动分派建议、SLA 风险预警。
