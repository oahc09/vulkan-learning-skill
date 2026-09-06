---
id: stage-16-bindless
title: Bindless 资源访问
order: 16
previous: stage-15-frame-graph-model
next: stage-17-gpu-driven
estimated_minutes: 12
---
# Learning Goal
理解从"每 Draw 绑定一套描述符"到"索引化全局资源数组"的转变，以及 Descriptor Indexing 在其中的 Core 地位。
# Position in the Main Flow
`传统: 每 Draw 绑定 DescriptorSet | Bindless: 绑定大数组 → Shader 内按索引取`
# Prerequisite Recall
- DescriptorSet 是 Shader 槽位到资源的接线。
- Descriptor Indexing 是 Vulkan 1.2 起 Core 的能力。
- Descriptor Buffer 是 VK_EXT 扩展，不是 Core。
# Opening Question
Context: 自助餐厅按次取餐：每吃一样都要去窗口报菜名（绑定）；会员制则是进门发张卡，餐区全开放，想吃哪个自己拿（索引）。
Question: 场景里有上千个物体、每个用不同贴图，"每个 Draw 前重新绑定 DescriptorSet"的开销会怎么变化？瓶颈在哪？
Think time: 建议思考 20 秒，想想 Draw 数量增长时绑定次数怎么涨。
Hint 1: 绑定本身虽轻，但成千上万次重复就是负担。
Hint 2: CPU 忙着换绑定，GPU 却在等活干。
Reveal: Draw 数增长时绑定次数线性增长，CPU 成为瓶颈；Bindless 思路是把资源放进大数组一次绑定，Draw 只带索引，把重复绑定从热路径里拿掉。
Bridge: 建立"一次绑定大数组 + Shader 内索引"的模型。
# Socratic Flow
## Q1
Context: 图书馆闭架借书 vs 开架阅览：前者每次都要管理员跑腿，后者自己按索书号取。
Question: Bindless 模式下，Shader 拿着索引去哪里取资源？这个"大书架"是什么？
Think time: 建议思考 20 秒，想想哪个 Vulkan 结构能装下大量资源引用。
Hint 1: 一个能容纳大量绑定槽位的描述符数组。
Hint 2: 依赖 Descriptor Indexing 提供的"可变数量数组 + 运行时更新"能力。
Reveal: 一个巨大的 DescriptorSet 数组（unbounded array）充当全场景资源表，绑定一次；Shader 用索引访问，靠 Descriptor Indexing（Core 1.2+）实现。
Bridge: 接到"资源表 + 索引"的两半。
Expected directions: 大描述符数组、索引访问。 If partial: 对比每 Draw 绑定。 If misconception: 提醒 Descriptor Buffer 是另一条 EXT 路线，不是这里的 Core 机制。
## Q2
Context: 开架阅览的前提是书架整理有序、借阅登记免了，但规则更严格：拿错号、书被换掉都要自己负责。
Question: Bindless 把灵活性交给了 Shader 内的索引，那它把哪些"正确性责任"也一并交给了谁？
Think time: 建议思考 20 秒，想想越界和悬空在 GPU 侧的表现。
Hint 1: 索引来自应用数据（比如顶点属性或 buffer），CPU 不再逐一核对。
Hint 2: 越界索引、指向已失效资源的索引不再被绑定环节拦住。
Reveal: 索引合法性与资源有效性责任转移到应用侧；需要配合资源生命周期管理与防御性钳制。这是显式哲学的延续：自由越大，责任越大。
Bridge: 完成"能力与责任同步转移"。
Expected directions: 索引合法性由应用保证。 If partial: 举越界例子。 If misconception: 指出 Validation 只能查绑定结构，查不了运行时索引值。
## Q3
Context: 快递柜集中放包裹，取件人各拿各的码；柜子管理方（驱动）只为这组柜子做一次登记。
Question: 除了减少绑定调用，Bindless 对渲染图、多线程录制这些现代架构有什么好处？
Think time: 建议思考 20 秒，想想"绑定状态"是不是全局可变状态。
Hint 1: 描述符绑定是命令流里的可变状态，多线程录制要小心交错。
Hint 2: 全局资源表绑定一次后，不同线程录制的 Draw 不再互相依赖绑定顺序。
Reveal: 绑定次数减少且状态更稳定，多线程录制与渲染图的 Pass 划分都更自由；这也是现代架构普遍把 Bindless 当基础设施的原因。
Bridge: 完成 Bindless 的动机与代价。
Expected directions: 状态稳定、利于并行。 If partial: 回到快递柜类比。 If misconception: 强调 Core/EXT 边界不能混。
# Reveal Rules
按"绑定瓶颈 → 资源表与索引 → 责任转移 → 架构收益"揭示；一次最多展示三张卡。
# Required Cards
- [Bindless](../knowledge-cards/concepts/bindless.md)
- [Bindless 演进](../knowledge-cards/evolution/bindless-evolution.md)
- [Descriptor Indexing](../knowledge-cards/objects/descriptor-indexing.md)
# Required Diagrams
- [Memory / Resource / Descriptor 图](../../assets/diagrams/resource-descriptor-map.png)
# Checkpoint
Question: Bindless 用什么换取"绑定一次、到处索引"？哪些责任随之下移？
Pass signals: 大描述符数组一次绑定 + Shader 索引；索引合法性与资源生命周期责任转移到应用。
# Completion
用户能复述 Bindless 的模型、Core（Descriptor Indexing）与扩展（Descriptor Buffer）边界、责任转移。
# Transition
资源和绑定都规模化之后，最后一道墙是"画什么"仍由 CPU 决定——下一阶段把决定权交给 GPU。
