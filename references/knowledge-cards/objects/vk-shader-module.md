---
id: vk-shader-module
type: object
stage: stage-04-pipeline
coverage: required
api_status: core
---
# VkShaderModule
- 一句话：封装可供 Pipeline 创建引用的 SPIR-V shader 代码。
- 为什么存在：将程序代码作为设备对象接入流水线构建。
- 一帧位置：Pipeline 准备阶段，不是 Draw 时的独立执行入口。
- 负责：承载 shader 代码；不负责：定义完整 graphics pipeline 或资源绑定值。
- 关系：被 Pipeline 创建信息引用；接口需与 PipelineLayout/阶段匹配。
- 心智模型：流水线的可编程部件，不是完整 Pipeline。
- Vulkan 1.4：Core。
- 检查：只有 ShaderModule 为什么还不能完成 Draw？
