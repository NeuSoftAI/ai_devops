# Design Adapter SDK

## 1. 产品化目标
将“设计资产 -> 代码生成输入”的能力抽象为统一 SDK，支持不同客户的设计工具差异。

## 2. 标准能力接口
- `extract_file_key(source_url)`
- `extract_node_id(source_url)`
- `get_file(file_key, options)`
- `get_nodes(file_key, node_ids, options)`
- `render_images(file_key, node_ids, options)`
- `fetch_binary(url)`

## 3. 插件模型
- 核心层：定义接口、错误码、鉴权与审计契约
- 适配层：`figma-adapter`、`custom-adapter`、`future-adapter`
- 编排层：Agent/服务按统一契约调用，不感知具体工具

## 4. 客户化二次开发方式
1. 复制 `examples/custom-adapter-template.md`。
2. 实现最小接口并通过评测用例。
3. 填写 `profiles/customer-*.yaml` 部署画像。
4. 接入 CI Gate 后再放量。

## 5. 与现有服务关系
- `services/mcp-figma-codegen` 是 `figma-adapter` 的参考实现。
- 后续可迁移为独立适配器包，减少耦合。
