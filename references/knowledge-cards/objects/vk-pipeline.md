---
id: vk-pipeline
type: object
stage: stage-04-pipeline
coverage: required
api_status: core
---
# VkPipeline
- 一句话：把 shader 与固定功能状态组合成 GPU 处理工作的可绑定规则集。
- 为什么存在：把大量执行规则预先确定，减少 Draw 时猜测。
- 一帧位置：绑定后解释 Draw 如何变成附件输出。
- 负责：阶段和状态组合；不负责：存储网格数据、附件像素或提交工作。
- 关系：引用 PipelineLayout；由 CommandBuffer 绑定；输出到 rendering attachment。
- 心智模型：加工规则，不是 shader 的别名。
- Vulkan 1.4：Core。
- 检查：Pipeline 比 Shader 多定义了什么？
