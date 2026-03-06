# Custom Adapter Template

## 最小实现清单
- 实现统一接口：extract/get/render/fetch
- 错误码映射到 SDK 标准错误
- 接入审计事件输出
- 提供健康检查与限流策略

## 验收标准
- URL 解析准确率 >= 99%
- 关键节点提取成功率 >= 98%
- 接口超时/鉴权失败可被编排层正确识别
