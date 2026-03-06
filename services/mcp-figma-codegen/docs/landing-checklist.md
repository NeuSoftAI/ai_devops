# 落地检查清单（MCP+Figma）

## 上线前
- [ ] FIGMA_TOKEN 已通过安全方式注入，不写入仓库
- [ ] MCP_HOST 与 MCP_PORT 已按环境设置
- [ ] mcp-config 已完成客户端接入
- [ ] 关键调用已接入审计日志
- [ ] 已设定失败降级（人工流程）

## 验收
- [ ] 可从 Figma URL 提取 file key/node id
- [ ] 可拉取节点图像并落地到目标目录
- [ ] 异常场景（token失效/超时）有可观测日志
