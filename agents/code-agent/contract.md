# Code Agent Contract

输入：结构化需求、规范、检索上下文
输出：代码草案、评审建议、修复建议

工具白名单：
- read_repo
- propose_patch
- run_static_check

风险等级：中-高
审批策略：禁止直写生产分支
