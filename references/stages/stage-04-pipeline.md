---
id: stage-04-pipeline
title: GPU 如何完成绘制
order: 4
previous: stage-03-command-model
next: stage-05-resource-model
estimated_minutes: 14
---
# Learning Goal
区分 Shader、Pipeline、PipelineLayout、Dynamic State 与 Dynamic Rendering 附件。
# Position in the Main Flow
`CommandBuffer → [Begin Rendering → Bind Pipeline/Resources → Draw → Attachment]`
# Prerequisite Recall
- CommandBuffer 记录 Draw，Queue 稍后执行。
# Opening Question
Context: 一条生产线收到原料后，需要程序步骤、固定机器和成品容器；GPU 收到 Draw 后也需要完整加工规则。
Question: 只有 Shader 这段程序，就足够把顶点完整变成画面吗？
Think time: 建议思考 20 秒，想想程序之外还有光栅化、测试和混合。
Hint 1: Shader 只负责可编程阶段。
Hint 2: 完整规则由 Graphics Pipeline 组合。
Reveal: Graphics Pipeline 将 Shader 与固定功能状态组合，规定 Draw 如何产生附件输出。
Bridge: 从 Pipeline 总体进入各组成部分和输出目标。
# Socratic Flow
## Q1
Context: 厨师负责可变化的烹饪动作，但传送带、切片机和装盘规则也属于整条生产线。
Question: Shader 和 Pipeline，哪个更像“工人程序”，哪个更像“整条生产线”？
Think time: 建议思考 20 秒，做一次配对。
Hint 1: Shader 是可编程步骤。
Hint 2: Pipeline 还包含固定功能状态和阶段组合。
Reveal: Shader 是 Pipeline 的可编程部件；Pipeline 是完整加工规则，不是 Shader 的别名。
Bridge: 接到 Vertex Input → Shader → Rasterization → Fragment → Tests/Blend。
Expected directions: Shader 是部分，Pipeline 组合固定/可编程阶段。 If partial: 举数据流。 If misconception: Pipeline 不是 Shader 别名。
## Q2
Context: 电器需要插座规格，也可能有可调旋钮；规格和当下旋钮位置不是一回事。
Question: PipelineLayout 和 Dynamic State 分别更像“插座规格”还是“可调旋钮”？
Think time: 建议思考 20 秒，按职责配对即可。
Hint 1: Layout 定义资源接口兼容性。
Hint 2: Dynamic State 允许录制命令时设置指定状态。
Reveal: PipelineLayout 是资源接口合同；Dynamic State 是 Pipeline 明确允许在 Draw 前调整的状态。
Bridge: 接到绑定 Pipeline、资源与动态状态的命令阶段。
Expected directions: 资源接口合同；Draw 时允许的状态值。 If partial: 区分接口与内容。 If misconception: Dynamic 不代表全部任意变化。
## Q3
Context: 开始一次绘画前，要把这次使用的画布摆好；Dynamic Rendering 也要明确当前输出目标。
Question: 它需要用什么信息指出“颜色写进哪张 Image”？
Think time: 建议思考 20 秒，不记结构名可答“附件清单”。
Hint 1: 清单引用 ImageView，而不是复制 Image。
Hint 2: VkRenderingInfo 聚合 VkRenderingAttachmentInfo。
Reveal: 开始 Dynamic Rendering 时，用 RenderingInfo 和 AttachmentInfo 指明当前 ImageView、范围及操作。
Bridge: 接到 `Begin Rendering → Draw → Color Attachment`；它不会自动创建资源或同步。
Expected directions: RenderingInfo/AttachmentInfo 引用 ImageView。 If partial: 追问是否创建 Image。 If misconception: 不自动同步或创建资源。
# Reveal Rules
按 shader stages → fixed function → layout → pipeline → dynamic state → attachment 揭示；RenderPass/Framebuffer 只读演进卡。
# Required Cards
- [VkShaderModule](../knowledge-cards/objects/vk-shader-module.md)
- [VkPipelineLayout](../knowledge-cards/objects/vk-pipeline-layout.md)
- [VkPipeline](../knowledge-cards/objects/vk-pipeline.md)
- [VkPipelineCache](../knowledge-cards/objects/vk-pipeline-cache.md)
- [Dynamic State](../knowledge-cards/objects/dynamic-state.md)
- [VkRenderingInfo](../knowledge-cards/objects/vk-rendering-info.md)
- [Dynamic Rendering 演进](../knowledge-cards/evolution/dynamic-rendering-evolution.md)
# Required Diagrams
- [Graphics Pipeline 图](../../assets/diagrams/graphics-pipeline-flow.png)
# Checkpoint
Question: Pipeline 与 Shader 的区别是什么？
Pass signals: Shader 是可编程阶段；Pipeline 组合阶段、固定功能与兼容接口。
# Completion
用户能描述 Vertex Input → Vertex Shader → Rasterization → Fragment Shader → Attachment。
# Transition
流水线知道怎样加工；下一步理解被加工的数据和输出图像究竟如何存储。
