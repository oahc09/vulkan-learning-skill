---
id: quiz-stage-04-pipeline
stage: stage-04-pipeline
level: 0
---
## R1（回忆）
Question: Pipeline 与 Shader 的关系是什么？
Expected: Shader 是 Pipeline 的可编程阶段，Pipeline 还包含固定功能阶段的整体状态。
If-wrong: 复习 [VkPipeline](../knowledge-cards/objects/vk-pipeline.md)。

## R2（理解）
Question: Pipeline Layout 描述什么，和 DescriptorSetLayout 什么关系？
Expected: Layout 声明 Pipeline 的全部资源接口（DescriptorSetLayout 集合与 Push Constant），是 Pipeline 与描述符之间的合同。
If-wrong: 复习 [VkPipelineLayout](../knowledge-cards/objects/vk-pipeline-layout.md)。

## R3（应用）
Question: Dynamic Rendering 下，渲染目标信息从哪里来？
Expected: 通过 RenderingInfo 在 vkCmdBeginRendering 时动态给出 attachment 信息，不再依赖预创建的 RenderPass/Framebuffer。
If-wrong: 复习 [VkRenderingInfo](../knowledge-cards/objects/vk-rendering-info.md)。
