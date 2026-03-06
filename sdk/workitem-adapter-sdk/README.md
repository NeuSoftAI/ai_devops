# Workitem Adapter SDK

## 1. 目标
将工单系统能力（Redmine/Jira/禅道/客户自研）抽象为统一 SDK，避免业务逻辑耦合单一供应商。

## 2. 标准接口
- `get_issue(issue_id)`
- `list_issues(project_id, filters)`
- `create_issue(payload)`
- `update_issue(issue_id, payload)`
- `add_note(issue_id, note)`
- `transition_issue(issue_id, status)`
- `get_project(project_id)`

## 3. 产品化原则
- 平台层只依赖 SDK 接口，不依赖具体 Redmine API。
- provider 差异由 adapter 实现并通过认证门禁。
- 新客户只需“新增适配器 + 客户画像配置”。
