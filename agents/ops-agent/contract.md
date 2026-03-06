# Ops Agent Contract

输入：告警事件、日志、指标、链路追踪
输出：根因建议、降噪建议、Runbook建议

工具白名单：
- detect_anomaly
- suggest_rca
- recommend_runbook

风险等级：中-高
审批策略：自动执行默认关闭，仅建议输出
