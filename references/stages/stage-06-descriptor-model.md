---
id: stage-06-descriptor-model
title: 资源如何连接 Shader
order: 6
previous: stage-05-resource-model
next: stage-07-synchronization
estimated_minutes: 14
---
# Learning Goal
解释 Shader 接口、SetLayout、PipelineLayout、Pool、Set 与 Update 的映射链。
# Position in the Main Flow
`Resources → [Update DescriptorSet → Bind with PipelineLayout] → Shader`
# Prerequisite Recall
- Buffer/ImageView/Sampler 是资源及其访问解释。
- PipelineLayout 定义资源接口合同。
# Opening Question
Context: 菜谱只写“加入一杯牛奶”，厨房仍要决定今天从哪一瓶取；Shader 的资源声明也只是一个槽位。
Question: Shader 说“我需要纹理”以后，运行时怎样把它连接到这一帧的具体 Image？
Think time: 建议思考 20 秒，先从“接口”和“具体内容”两层来猜。
Hint 1: 先定义槽位长什么样，再把实际资源填进去。
Hint 2: DescriptorSetLayout 定义槽位，DescriptorSet 携带当前绑定。
Reveal: Descriptor 系统把 Shader 接口与具体 Buffer/ImageView/Sampler 连接起来。
Bridge: 建立 `Shader 接口 → Layout → Set → Resource`。
# Socratic Flow
## Q1
Context: 同一张报销表模板可以反复填写不同数据，模板和已填表格不是同一份东西。
Question: DescriptorSetLayout 与 DescriptorSet，哪个是“空模板”，哪个是“已填内容”？
Think time: 建议思考 20 秒，直接配对即可。
Hint 1: 名称含 Layout 的对象描述结构。
Hint 2: DescriptorSet 按 Layout 分配并更新具体资源。
Reveal: SetLayout 定义 binding 结构；DescriptorSet 携带当前资源映射，二者分离便于复用接口。
Bridge: 接到 Layout 兼容性和运行时 Set 绑定。
Expected directions: Layout 与实例内容分离。 If partial: 区分 SetLayout 和 Set。 If misconception: Layout 不持有资源。
## Q2
Context: 系统既要规定整排插座的规格，也要有仓库发放可填写的表单；两者职责完全不同。
Question: PipelineLayout 和 DescriptorPool，哪个管接口合同，哪个管 Set 的分配？
Think time: 建议思考 20 秒，做一次二选一配对。
Hint 1: PipelineLayout 组合多个 SetLayout 和 push constants。
Hint 2: DescriptorPool 是 DescriptorSet 的分配域。
Reveal: PipelineLayout 站在 Pipeline/Shader 接口侧；DescriptorPool 只负责 Set 存储与分配。
Bridge: 接到 `PipelineLayout ↔ compatible SetLayout → allocated Set`。
Expected directions: Pipeline 接口组合；Set 分配域。 If partial: 追问 Pool 是否绑定。 If misconception: Pool 不描述 Shader 接口。
## Q3
Context: 地址簿保存“联系人 → 地址”的映射，并不会把那个人搬进本子里；Descriptor Update 也类似。
Question: 更新 DescriptorSet 时，是复制整份资源，还是写入“去哪里访问资源”的映射？
Think time: 建议思考 20 秒，先选“复制/映射”。
Hint 1: 大纹理不会被复制进小小的 DescriptorSet。
Hint 2: Update 写入 Buffer、ImageView、Sampler 等 descriptor 信息。
Reveal: Update 填写资源映射；绑定兼容 DescriptorSet 后，Shader 按 set/binding 访问实际资源。
Bridge: 完成 `Shader → Layout → Update/Bind Set → Resource`。
Expected directions: binding 映射与兼容 layout。 If partial: 接回 resource view。 If misconception: update 不复制底层数据。
# Reveal Rules
传统 DescriptorSet 是基础主线；Indexing 只作 Core 现代方向，Descriptor Buffer 明确标 EXT。
# Required Cards
- [VkDescriptorSetLayout](../knowledge-cards/objects/vk-descriptor-set-layout.md)
- [VkPipelineLayout](../knowledge-cards/objects/vk-pipeline-layout.md)
- [VkDescriptorPool](../knowledge-cards/objects/vk-descriptor-pool.md)
- [VkDescriptorSet](../knowledge-cards/objects/vk-descriptor-set.md)
- [Descriptor Update](../knowledge-cards/objects/descriptor-update.md)
- [Descriptor Indexing](../knowledge-cards/objects/descriptor-indexing.md)
- [Descriptor Buffer](../knowledge-cards/objects/descriptor-buffer.md)
- [资源绑定流程](../knowledge-cards/flows/resource-binding-flow.md)
# Required Diagrams
- [Memory / Resource / Descriptor 图](../../assets/diagrams/resource-descriptor-map.png)
# Checkpoint
Question: DescriptorSetLayout、PipelineLayout 和 DescriptorSet 各自描述什么？
Pass signals: 单个 set 接口；Pipeline 的 set/push 接口组合；具体绑定内容。
# Completion
用户能复述 Shader → Layout → Set → Resource 的连接。
# Transition
资源能被 Shader 找到后，还要保证并行 GPU 在正确时间看到正确内容。
