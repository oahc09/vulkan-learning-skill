---
id: stage-09-vulkan14-modern
title: Vulkan 1.4 现代能力与演进
order: 9
previous: stage-08-presentation
next: stage-10-lifecycle
estimated_minutes: 10
---
# Learning Goal
把现代 Core 机制放回完整一帧，准确区分扩展方向并复述全局模型。
# Position in the Main Flow
`Discover → Resources → Commands → [Dynamic Rendering] → [Synchronization2/Timeline] → Present`
# Prerequisite Recall
- 已完成设备、命令、流水线、资源、descriptor、同步与呈现主线。
# Opening Question
Context: 新版导航软件能让路线更清楚，却不会替你造公路或开车；现代 Vulkan 机制也主要改善表达方式。
Question: 回看整帧，哪些现代机制让渲染和同步更直接，却没有取消应用的管理责任？
Think time: 建议思考 20 秒，先回忆 Dynamic Rendering 和 Synchronization2。
Hint 1: 一个简化附件声明，一个统一依赖表达。
Hint 2: Timeline Semaphore 还用数值表达长期 GPU 进度。
Reveal: Dynamic Rendering、Synchronization2 和 Timeline Semaphore 构成课程中的现代 Core 主线。
Bridge: 逐个回顾它们改进了什么、没有替应用做什么。
# Socratic Flow
## Q1
Context: 把“提前装订整套表格”换成“开始工作时填写本次清单”，手续更轻，但工作本身仍要做。
Question: Dynamic Rendering 简化了哪份清单，又没有替应用创建哪些东西？
Think time: 建议思考 20 秒，分别回答“简化”和“没做”。
Hint 1: 它直接声明本次 Image Attachments。
Hint 2: 它不创建 Image、Pipeline，也不自动同步。
Reveal: Dynamic Rendering 简化当前渲染实例的附件表达，传统 RenderPass 路径仍有效，但不再是本课主线。
Bridge: 读取 Dynamic Rendering 演进卡并接回 Draw。
Expected directions: 直接描述当前附件；不创建资源/Pipeline/同步。 If partial: 对比 RenderPass 背景。 If misconception: 不是无状态渲染。
## Q2
Context: 一份清晰交接单写明谁写、谁读；一块里程牌显示任务进度到了几号。
Question: Synchronization2 和 Timeline Semaphore，哪个像交接单，哪个像里程牌？
Think time: 建议思考 20 秒，做一次配对。
Hint 1: Synchronization2 统一阶段、访问和依赖表达。
Hint 2: Timeline Semaphore 用递增值表达进度。
Reveal: 前者让提交和 Barrier 范围更明确，后者让多次 GPU 进度更自然；两者职责不同。
Bridge: 接回 Fence/Semaphore/Barrier 作用域。
Expected directions: 依赖/提交范围；按值的长期进度。 If partial: 区分 barrier 与 semaphore。 If misconception: 都不自动推导资源依赖。
## Q3
Context: 应用商店里很热门的插件，也不等于操作系统自带功能；Vulkan 扩展同样不能因为常见就叫 Core。
Question: Descriptor Buffer、Mesh Shader、Ray Tracing 属于 Vulkan 1.4 Core，还是需要单独支持的扩展方向？
Think time: 建议思考 20 秒，这是个二选一。
Hint 1: 名称里常见 EXT 或 KHR 后缀。
Hint 2: 它们分别属于 VK_EXT_descriptor_buffer、VK_EXT_mesh_shader 和 KHR Ray Tracing 扩展族。
Reveal: 三者都不是 Vulkan 1.4 Core；使用前必须查询并启用对应扩展与 feature。
Bridge: 读取扩展路线卡，保持 Core/Extension 边界。
Expected directions: EXT/KHR 扩展状态。 If partial: 常见不等于 Core。 If misconception: 版本号不吸收所有扩展。
## Q4
Context: 最后一关像把地铁线路从起点讲到终点，不用背每个站的施工参数，只要顺序和换乘关系正确。
Question: 能从“发现 GPU”开始，用六小步把一帧讲到“屏幕显示”吗？
Think time: 建议思考 30 秒，慢慢串起来就好。
Hint 1: 设备 → 资源 → 命令 → Pipeline/Draw。
Hint 2: 再接 Queue 提交 → 同步 → Present。
Reveal: 完整主线是发现设备 → 准备资源 → 记录命令 → Pipeline/Dynamic Rendering 绘制 → Queue/Synchronization2 → Present。
Bridge: 回到 frame-rendering-flow 卡，完成课程总复述。
Expected directions: device → resources → command/pipeline/render → queue/sync → present。 If partial: 只补缺失环节。 If misconception: 回到对应 Stage 复盘。
# Reveal Rules
不堆新术语；先回顾已学 Core，再明确扩展标签，最后让用户主动综合。
# Required Cards
- [Dynamic Rendering 演进](../knowledge-cards/evolution/dynamic-rendering-evolution.md)
- [Synchronization2 演进](../knowledge-cards/evolution/synchronization2-evolution.md)
- [现代扩展路线](../knowledge-cards/evolution/extension-roadmap.md)
- [一帧现代渲染流程](../knowledge-cards/flows/frame-rendering-flow.md)
# Required Diagrams
- [一帧流程图](../../assets/diagrams/frame-rendering-flow.png)
- [核心对象关系总图](../../assets/diagrams/core-object-map.png)
# Checkpoint
Question: 请区分三项 Core 现代主线与三项非 Core 扩展方向，并复述完整一帧。
Pass signals: Dynamic Rendering/Synchronization2/Timeline；Descriptor Buffer/Mesh Shader/Ray Tracing；完整六段流程。
# Completion
用户能准确复述全局对象关系且不把扩展误称为 Core；课程状态变为 COURSE_COMPLETE。
# Transition
Foundation 完成：你现在有两个出口——说"开始复习"巩固薄弱点，或继续 Level 1 学习对象生命周期（Stage 10～13）。
