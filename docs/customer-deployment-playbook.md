# 客户现成部署手册（产品化）

## 1. 部署目标
在客户现有环境中快速上线 AI-DevOps 能力，不强依赖单一设计工具，通过 SDK 插件实现二次开发。

## 2. 交付包构成
- Core Platform：model-gateway、rag-service、eval-service、audit-service
- Adapter SDK：design-adapter-sdk
- Provider Adapter：figma-adapter 或 custom-adapter
- Governance Pack：审批策略、审计规则、成本阈值
- Ops Pack：监控项、告警规则、回滚预案

## 3. 三种部署模式
### A. 标准私有化（推荐）
- 客户内网部署 Core + SDK + Adapter
- 外部仅放行必要 API 域名（如 Figma）

### B. 全离线模式（适合强监管）
- 仅接入客户自研设计平台
- 禁止外网依赖

### C. 混合模式
- 核心服务内网，部分设计源通过安全网关访问

## 4. 客户二次开发流程
1. 选择 `profiles/customer-*.yaml`
2. 按 SDK 接口实现 provider adapter
3. 通过评测与门禁后接入生产
4. 运行期持续审计与成本复盘

## 5. 关键注意事项
- 客户密钥、证书必须接入客户密管系统
- 不同客户必须隔离配置与审计数据
- 新适配器上线必须先影子运行再放量
