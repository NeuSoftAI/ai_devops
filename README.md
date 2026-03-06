# AI DevOps Blueprint Platform

## 1. 项目目标
本项目用于落地企业全私有化 AI-Driven DevOps 蓝图，采用“半自动执行（低风险自动、高风险审批）”策略，优先完成 P0：需求到代码 + 工程质量闭环。

核心目标：
- 提升交付效率：缩短需求到上线周期
- 提升质量稳定性：降低变更失败率、缩短 MTTR
- 控制综合成本：建立单位任务成本可观测与预算门禁

## 2. 目录结构
- `docs/`：架构、控制点、P0设计、能力矩阵
- `architecture/`：架构演进与图示资料
- `governance/`：治理策略、安全合规、权限基线
- `roadmap/`：0-30、30-90、90-180天路线图
- `services/`：平台服务（模型网关/RAG/评测/审计）
- `sdk/`：产品化SDK层（设计源适配SDK、客户化二开模板）
- `agents/`：业务智能体定义（需求、代码、质量等）
- `evaluations/`：离线评测集、指标与基准
- `platform/`：工程平台集成（CI/CD、可观测、发布门禁）
- `data/`：数据分层与资产治理说明
- `scripts/`：初始化与运维脚本

## 3. 设计理念
1) 治理先行：任何 AI 自动化必须可追踪、可回滚、可审计。
2) 评测驱动：先定义指标与门禁，再推广自动化能力。
3) 最小可用闭环：先打通 P0 四条链路，再扩展到运维与DX。
4) 分层解耦：业务流、数据流、控制流独立演进。

## 4. 快速启动（项目管理视角）
1. 研读 `docs/p0-solution-design.md` 明确首期能力边界。
2. 用 `docs/ai-devops-control-points.md` 设定阶段门禁。
3. 按 `roadmap/roadmap-180d.md` 分配团队与里程碑。
4. 以 `governance/governance-baseline.md` 建立审批与审计流程。
5. 先按 `sdk/design-adapter-sdk/README.md` 选择或实现设计源适配器，再接入 `services/mcp-figma-codegen/README.md` 参考实现。

## 5. 首期验收标准（P0）
- 每条能力链路都具备：可执行流程 + 可观测指标 + 可回滚策略
- 高风险动作审批覆盖 100%
- 上线后连续 2 次迭代可稳定运行且指标可解释

## 6. 注意事项
- 不要在未设评测阈值时扩大自动化执行范围。
- 不要让 Agent 拥有默认写权限到生产环境。
- 不要把“模型效果”与“流程效果”混为一谈，需拆分归因。

## 8. 研发与治理必读
- 架构优化待办：`docs/architecture-optimization-backlog.md`
- 开发规范：`governance/development-standards.md`
- Review清单：`governance/review-checklist.md`
- 乐高化评估：`docs/lego-productization-assessment.md`
- 维护与风险手册：`docs/maintenance-and-risk-playbook.md`

## 9. 适配器认证与上线门禁
- Manifest 模板：`sdk/design-adapter-sdk/certification/adapter-manifest.template.yaml`
- 兼容性测试模板：`evaluations/adapter-certification/compatibility-test.template.yaml`
- CI 门禁模板：`platform/ci-gates/adapter-certification-gate.template.yml`
- 认证检查清单：`sdk/design-adapter-sdk/certification/certification-checklist.md`
- Workitem Manifest 模板：`sdk/workitem-adapter-sdk/certification/workitem-adapter-manifest.template.yaml`
- Workitem 兼容性测试模板：`evaluations/workitem-adapter-certification/compatibility-test.template.yaml`
- Workitem CI 门禁模板：`platform/ci-gates/workitem-adapter-certification-gate.template.yml`

## 10. 当前项目风险清单
- 风险登记：`docs/current-project-risk-register.md`

## 11. MCP Redmine 功能手册
- 功能与操作手顺：`docs/mcp-redmine-feature-handbook.md`

## 7. 已接入首个业务服务与SDK策略
- Figma 参考适配服务：`services/mcp-figma-codegen/`
- 设计源适配SDK：`sdk/design-adapter-sdk/`
- Redmine 参考适配服务：`services/mcp-redmine-assistant/`
- 工单适配SDK：`sdk/workitem-adapter-sdk/`
- 客户化产品策略：`docs/customer-productization-strategy.md`
