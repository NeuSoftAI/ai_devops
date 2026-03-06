# P0 方案设计（0-90天）

## 一、范围（必须上线）
1. 需求分析 + 文档生成
2. 代码生成 + 代码评审建议
3. 缺陷修复建议
4. 测试用例生成 + 回归优化

## 二、技术组件（全私有化）
- 模型网关：统一模型访问、路由、降级
- RAG服务：知识分片、检索、引用追踪
- 设计源适配SDK：统一设计资产接口（Figma/自研平台/其他工具）
- MCP+Figma服务：作为 SDK 的首个参考适配器实现
- Agent编排：任务流、工具调用、策略拦截
- 评测服务：离线回放、线上对比、指标计算
- CI门禁插件：将评测结果接入流水线
- 审计服务：全链路日志与审批追踪

## 三、执行模式
- 低风险任务：自动执行并记录审计
- 中风险任务：建议优先，人工一键确认
- 高风险任务：强制审批 + 可回滚演练

## 四、关键接口
- `需求输入 -> 结构化需求`
- `结构化需求 -> 设计源SDK资产提取 -> 代码与测试建议`
- `代码变更 -> 风险评分 -> 发布门禁`
- `运行结果 -> 评测回写 -> 策略更新`

## 六、MCP+Figma 落地映射
- 服务目录：`services/mcp-figma-codegen/`
- 核心配置：`services/mcp-figma-codegen/config/`
- 启动脚本：`services/mcp-figma-codegen/scripts/start.ps1`
- 检查清单：`services/mcp-figma-codegen/docs/landing-checklist.md`

## 七、SDK化要求（产品化交付）
- SDK目录：`sdk/design-adapter-sdk/`
- 客户画像：`sdk/design-adapter-sdk/profiles/`
- 自定义适配器模板：`sdk/design-adapter-sdk/examples/custom-adapter-template.md`

## 五、P0验收
- 四条链路全部可运行
- 每条链路有至少3个可量化指标
- 出现误判时可在5分钟内切换为纯人工流程
