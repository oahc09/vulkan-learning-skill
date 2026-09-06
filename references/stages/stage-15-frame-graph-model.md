---
id: stage-15-frame-graph-model
title: 渲染图如何工作
order: 15
previous: stage-14-frame-graph-motivation
next: stage-16-bindless
estimated_minutes: 12
---
# Learning Goal
建立渲染图的运行心智模型：声明 Pass 与资源 → 构建依赖图 → 自动放置 Barrier、管理资源生命周期与临时资源。
# Position in the Main Flow
`帧开始 → [声明 Pass/资源 → 构图 → 推导执行计划] → 逐 Pass 录制`
# Prerequisite Recall
- 渲染图的动机：从"谁写谁读"推导同步。
- Barrier、layout 转换、资源回收都依赖"生产者-消费者"信息。
# Opening Question
Context: 快递分拣中心：包裹（资源）按运单（Pass 依赖）自动规划路线，中转仓（临时资源）按需租用、用完归还。
Question: 如果渲染图知道每个 Pass 的读写集合，它能替你做出哪三类决定？
Think time: 建议思考 20 秒，从同步、资源、时机三个角度想。
Hint 1: 同步：哪些 Pass 之间要插什么 Barrier。
Hint 2: 资源：哪些中间图像可以复用同一块显存；时机：资源最早何时创建、最晚何时回收。
Reveal: 三类决定：自动放置 Barrier 与 layout 转换；对生命周期不重叠的临时资源做显存复用（别名）；按依赖拓扑决定创建与回收时机。
Bridge: 建立"声明 → 构图 → 三类自动决定"的模型。
# Socratic Flow
## Q1
Context: 项目甘特图：任务卡片（Pass）与交付物（资源）一目了然，谁阻塞谁看图就知道。
Question: 渲染图构建后得到什么结构？"Pass A 读 Pass B 写的图"在这张结构里表现为什么？
Think time: 建议思考 20 秒，想想图的"边"是什么。
Hint 1: 节点是 Pass，边是资源依赖。
Hint 2: B → A 的一条边，就是一段执行顺序约束。
Reveal: 构建出的有向无环图以 Pass 为节点、资源读写为边；执行时按拓扑序排布，边被翻译成 Barrier/Semaphore。
Bridge: 接到"图结构是依赖的可执行表达"。
Expected directions: DAG、拓扑序。 If partial: 用甘特图类比提醒。 If misconception: 指出环意味着设计错误（一个 Pass 依赖自己）。
## Q2
Context: 会议室复用：两个不同时段的会可以用同一间房；只有时间重叠才需要加房间。
Question: 阴影贴图在光照 Pass 用完后没人再读，后处理的临时图像与它生命周期不重叠——图能做出什么优化？
Think time: 建议思考 20 秒，回到"生命周期不重叠"四个字。
Hint 1: 显存是大头，临时图像不少。
Hint 2: 不重叠就能复用同一块显存。
Reveal: 生命周期不重叠的临时资源可以显存别名复用，整帧临时显存峰值显著下降；这是渲染图除同步外最重要的收益。
Bridge: 完成"同步正确性 + 显存效率"双收益。
Expected directions: 显存别名/复用。 If partial: 回到会议室类比。 If misconception: 纠正"渲染图只是为了少写代码"。
## Q3
Context: 导航软件重新规划路线不需要你重开一遍地图；图是可以增量演进的。
Question: 渲染图是 Vulkan 对象吗？它和 VkRenderingInfo、Synchronization2 是什么关系？
Think time: 建议思考 20 秒，回忆架构模式与 API 的区别。
Hint 1: 渲染图是一个架构模式，不是 Core 里的某个 Vk 句柄。
Hint 2: 它产出的还是 Dynamic Rendering 命令与 Synchronization2 依赖。
Reveal: 渲染图是应用侧架构模式；最终仍落地为 vkCmdBeginRendering 与 DependencyInfo 等现代 API 调用，两者是"规划层与执行层"的关系。
Bridge: 完成"规划层 → 执行层"的完整图景。
Expected directions: 架构模式、落地为现有 API。 If partial: 列出产出物。 If misconception: 纠正"渲染图取代 Vulkan"的想象。
# Reveal Rules
按"DAG → 显存复用 → 架构模式定位"揭示；一次最多展示三张卡。
# Required Cards
- [Frame Graph](../knowledge-cards/concepts/frame-graph.md)
- [VkRenderingInfo](../knowledge-cards/objects/vk-rendering-info.md)
- [Pipeline Barrier](../knowledge-cards/objects/pipeline-barrier.md)
# Required Diagrams
- [一帧流程图](../../assets/diagrams/frame-rendering-flow.png)
# Checkpoint
Question: 渲染图构建后能自动做出哪三类决定？它最终落地为什么？
Pass signals: Barrier/layout 自动放置、临时资源显存复用、生命周期时机；落地为 Dynamic Rendering 与 Synchronization2 调用。
# Completion
用户能复述渲染图"声明 → 构图 → 三类自动决定 → 落地现代 API"的模型。
# Transition
同步被图接管了，下一个手工负担是逐次绑定描述符——看看 Bindless 怎么解。
