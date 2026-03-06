# Adapter Certification Package

本目录定义适配器上线认证标准，目标是保证“可插拔不降质”。

包含内容：
- `adapter-manifest.template.yaml`：适配器能力与治理声明模板
- `../../evaluations/adapter-certification/compatibility-test.template.yaml`：兼容性测试模板
- `../../platform/ci-gates/adapter-certification-gate.template.yml`：CI门禁模板

认证流程：
1. 填写 adapter manifest
2. 运行兼容性测试套件
3. 通过 CI 门禁
4. 进入 shadow -> canary -> full 放量
