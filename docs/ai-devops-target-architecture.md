# AI-DevOps 目标架构（全私有化）

## 一、三层四域
### 1) 业务执行层
- Plan：需求分析、验收条件生成、任务拆解
- Code：代码生成、评审建议、缺陷修复建议
- Test：测试用例生成、回归优化、风险分层验证
- Release/Deploy/Operate/Monitor：由 P1/P2 逐步扩展

### 2) 数据知识层
- 数据采集：代码仓、流水线日志、测试报告、工单、告警
- 数据治理：清洗、脱敏、分级授权、血缘追踪
- 知识检索：企业知识库、案例库、运行手册、规范库
- 设计源适配层（SDK）：统一接入 Figma/自研设计平台/其他设计工具
- 反馈学习：人工反馈、评测结果、线上效果回写

### 3) 治理控制层
- 模型与策略治理：模型路由、提示词版本、策略版本
- 安全与合规：RBAC、审批流、操作审计、数据边界
- 成本治理：预算、配额、调用限流、缓存命中率
- 平台工程：模板化接入、统一观测、统一发布门禁

## 二、12模块闭环
1. 需求智能体
2. 代码智能体
3. 质量智能体
4. 知识检索层（RAG）
5. 评测中心
6. 策略与权限中心
7. 发布风险引擎
8. 可观测与AIOps
9. 成本治理中心
10. 审计追踪中心
11. 开发者门户
12. 数据管理层

## 三、闭环原则
- 任何 AI 输出进入生产前必须通过评测门禁与策略门禁。
- 任何自动执行动作必须可回滚、可审批、可审计。
- 线上结果必须回写评测中心，驱动下一轮优化。

## 四、模块落地映射（当前工程）
- 需求智能体：`agents/requirement-agent/`
- 代码智能体：`agents/code-agent/`
- 质量智能体：`agents/quality-agent/`
- 知识检索层（RAG）：`services/rag-service/`
- 评测中心：`services/eval-service/`
- 策略与权限中心：`services/policy-center/`
- 发布风险引擎：`services/release-risk-engine/`
- 可观测与AIOps：`services/ops-insight-service/` + `platform/observability/`
- 成本治理中心：`platform/ci-gates/`（门禁）+ `docs/maintenance-and-risk-playbook.md`（指标）
- 审计追踪中心：`services/audit-service/`
- 开发者门户：`services/developer-portal-backend/`
- 数据管理层：`services/data-management-service/` + `data/`

## 五、产品化扩展层
- 设计源适配SDK：`sdk/design-adapter-sdk/`
- Figma参考适配实现：`services/mcp-figma-codegen/`
- 适配器认证流程包：`sdk/design-adapter-sdk/certification/`
- 工单适配SDK：`sdk/workitem-adapter-sdk/`
- Redmine参考适配实现：`services/mcp-redmine-assistant/`
- 工单适配器认证流程包：`sdk/workitem-adapter-sdk/certification/`
