---
id: stage-17-gpu-driven
title: GPU-driven 渲染
order: 17
previous: stage-16-bindless
next: none
estimated_minutes: 12
---
# Learning Goal
理解 GPU-driven 渲染的核心思想：把"画什么、画多少"的决定从 CPU 移到 GPU，用 indirect 与 compute 组合实现。
# Position in the Main Flow
`传统: CPU 剔除 → 生成 Draw 列表 → 提交 | GPU-driven: GPU 剔除 → GPU 生成 Draw → 执行`
# Prerequisite Recall
- Queue 提交是 CPU → GPU 的单向工作移交。
- Compute 队列与图形队列是并行的执行能力。
- Bindless 提供了 GPU 侧自由取资源的前提。
- Mesh Shader 属于 VK_EXT 扩展，不是 Vulkan 1.4 Core。
# Opening Question
Context: 之前所有阶段里，"这一帧画哪些物体"都是 CPU 提前算好、写成命令清单交给 GPU 的。
Question: 当场景里有百万个物体而视野里只有几千个时，"CPU 逐个剔除、逐个登记 Draw"的流程哪里出了问题？
Think time: 建议思考 20 秒，想想 CPU 每帧要做多少次判断和登记。
Hint 1: 剔除是高度并行的判断，却跑在串行的 CPU 上。
Hint 2: 生成的 Draw 清单本身也是 CPU 的负担。
Reveal: 剔除与 Draw 生成天然是大规模并行任务，放 GPU 上做更合适；这就是 GPU-driven 的出发点——决定权与数据都在 GPU，CPU 只下达"处理这一批"的总指令。
Bridge: 建立"决定权下移"的主线。
# Socratic Flow
## Q1
Context: 中央厨房不必逐单通知厨师，而是贴出整批订单，厨师长现场决定先做哪道。
Question: "GPU 自己决定画什么"需要什么能力：它能把生成 Draw 这件事当成一次什么任务来执行？
Think time: 建议思考 20 秒，想想哪种着色阶段适合"生成清单"。
Hint 1: 剔除、生成清单不是画像素，是数据处理。
Hint 2: 用 Compute pass 处理物体列表，产出 draw 参数。
Reveal: 用 Compute pass 对候选物体做剔除与 LOD 选择，把结果写成 indirect draw 的参数缓冲；图形队列随后一次 Draw Indirect 执行整批。
Bridge: 接到"compute 生成 → indirect 执行"的组合。
Expected directions: compute 剔除、indirect 绘制。 If partial: 对比 CPU 登记。 If misconception: 指出不是新管线类型，是现有能力的组合。
## Q2
Context: 快递分拣机器直接把包裹送上传送带，人不再逐件搬运；但传送带上游得有人保证包裹格式正确。
Question: GPU 生成的 draw 参数 CPU 未见就执行了，这对同步和资源准备提出什么要求？
Think time: 建议思考 20 秒，想想"GPU 写、GPU 读"的依赖。
Hint 1: compute 写参数缓冲，图形读它，是一对 GPU 内依赖。
Hint 2: Barrier/Semaphore 与 Bindless 资源表是前提。
Reveal: 需要 compute → graphics 的显式依赖（Barrier/Semaphore），参数与资源经 Bindless 提供；GPU-driven 是前面所有现代机制的集成点。
Bridge: 完成"现代机制拼图"。
Expected directions: 显式依赖、Bindless 前提。 If partial: 回顾 Stage 7 的三类依赖。 If misconception: 强调依赖不会因为都在 GPU 就自动成立。
## Q3
Context: Mesh Shader 提供了另一种把"生成几何任务"放进 GPU 的入口，但它是扩展。
Question: Mesh Shader 与本阶段的 compute + indirect 路线是什么关系？可以把它当成 Core 吗？
Think time: 建议思考 20 秒，回忆 Core/EXT 标注规则。
Hint 1: 两者都服务于"GPU 决定生成什么"。
Hint 2: Mesh Shader 是 VK_EXT_mesh_shader，不是 Vulkan 1.4 Core。
Reveal: Mesh Shader 是并行的另一入口（按 meshlet 生成几何），与本路线互补；它属于扩展能力，教学上标注为方向而非主线。
Bridge: 完成 Level 2 收束：声明帧 → 推导依赖 → 索引资源 → GPU 决定绘制。
Expected directions: 扩展定位、与 compute 路线互补。 If partial: 用 accuracy-baseline 提醒。 If misconception: 纠正"新 API 都是 Core"的直觉。
# Reveal Rules
按"决定权下移 → compute+indirect → 同步与资源前提 → 扩展边界"揭示；一次最多展示三张卡。
# Required Cards
- [GPU-driven](../knowledge-cards/concepts/gpu-driven.md)
- [Extension Roadmap](../knowledge-cards/evolution/extension-roadmap.md)
- [VkDependencyInfo](../knowledge-cards/objects/vk-dependency-info.md)
- [Bindless](../knowledge-cards/concepts/bindless.md)
# Required Diagrams
- [一帧流程图](../../assets/diagrams/frame-rendering-flow.png)
# Checkpoint
Question: GPU-driven 把哪些决定移到了 GPU？它依赖哪些前面学过的机制？
Pass signals: 剔除与 Draw 生成移到 GPU；依赖 compute→graphics 显式同步与 Bindless 资源；Mesh Shader 是扩展方向的另一入口。
# Completion
用户能复述 GPU-driven 的动机、实现组合与 Core/EXT 边界。
# Transition
Level 2 到此完整：你已经有了从基础对象到现代架构的整幅地图。后续可以按兴趣深入性能与引擎设计，或随时回来复习。
