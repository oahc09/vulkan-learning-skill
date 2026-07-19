---
id: stage-02-device-model
title: Vulkan 如何连接 GPU
order: 2
previous: stage-01-rendering-flow
next: stage-03-command-model
estimated_minutes: 12
---
# Learning Goal
解释 Instance、PhysicalDevice、Device、Queue Family 与 Queue 的选择链。
# Position in the Main Flow
`Application → [Instance → PhysicalDevice → Device → Queue] → Frame Work`
# Prerequisite Recall
- 一帧最终要把命令提交到 Queue。
# Opening Question
Context: 买电脑时你会先列出候选显卡、查看参数，再决定使用哪一块；应用面对多 GPU 也需要类似流程。
Question: 应用应该直接“创建一块 GPU”，还是先看看系统里有哪些 GPU 可选？
Think time: 建议思考 20 秒，先选一个再说理由。
Hint 1: 物理显卡早已存在，应用不会把硬件凭空造出来。
Hint 2: 先建立 Vulkan 入口，再枚举物理设备候选。
Reveal: 应用通过 VkInstance 进入 Vulkan，枚举系统暴露的 VkPhysicalDevice，再查询和选择。
Bridge: 建立 `Instance → PhysicalDevice`，下一步看如何比较候选。
# Socratic Flow
## Q1
Context: 招人前要先看到候选名单；选 GPU 也不能闭着眼直接用。
Question: 哪个对象像 Vulkan 的“大门”，哪个对象代表名单里的物理 GPU 候选？
Think time: 建议思考 20 秒，名字不熟也可说“大门/候选”。
Hint 1: 大门以 Instance 结尾，候选名称里有 Physical。
Hint 2: 答案是 VkInstance 和 VkPhysicalDevice。
Reveal: VkInstance 是发现入口；VkPhysicalDevice 是被枚举和查询的候选，不由应用创建。
Bridge: 接到 `Application → Instance → PhysicalDevice`。
Expected directions: Instance 入口、枚举 PhysicalDevice。 If partial: 追问是否由应用创造。 If misconception: 句柄不创造硬件。
## Q2
Context: 比较候选人时要看客观资料、可选技能和能承担的岗位；GPU 也有三类信息。
Question: 选择 GPU 前，应用需要查询哪些“参数、可选能力和工作岗位”？
Think time: 建议思考 20 秒，先用白话回答三类信息。
Hint 1: 固定参数/限制是一类，可启用能力是一类，队列能做什么是一类。
Hint 2: 它们对应 Properties、Features 和 Queue Families。
Reveal: Properties 描述事实与限制，Features 描述可启用能力，Queue Families 描述可提供的工作类型。
Bridge: 接到“先查询，再选择并启用”，避免把支持误当成已启用。
Expected directions: Properties/Features/Queue Families 查询。 If partial: 区分支持与启用。 If misconception: Core 不等于自动开启。
## Q3
Context: 选中一家物流公司后，还要签服务合同并找到具体收件窗口；选中 GPU 后也不能直接把命令扔给硬件。
Question: VkDevice 和 VkQueue 分别更像“使用合同”还是“工作提交窗口”？
Think time: 建议思考 20 秒，做一次配对就好。
Hint 1: Device 表示应用启用了哪些能力；Queue 接收工作提交。
Hint 2: VkDevice 是逻辑使用环境，VkQueue 是提交入口。
Reveal: 应用基于 PhysicalDevice 创建 VkDevice，并从指定 Queue Family 获得 VkQueue。
Bridge: 完成 `Instance → PhysicalDevice 查询 → Device → Queue`。
Expected directions: Device 是逻辑使用环境，Queue 是提交入口。 If partial: 区分 Queue Family。 If misconception: Device 不是显卡本体。
# Reveal Rules
按发现→查询→选择/启用→获取入口揭示；一次最多展示三张卡。
# Required Cards
- [VkInstance](../knowledge-cards/objects/vk-instance.md)
- [VkPhysicalDevice](../knowledge-cards/objects/vk-physical-device.md)
- [VkDevice](../knowledge-cards/objects/vk-device.md)
- [Features / Properties](../knowledge-cards/objects/features-properties.md)
- [Queue Family](../knowledge-cards/objects/queue-family.md)
- [VkQueue](../knowledge-cards/objects/vk-queue.md)
- [Layer / Extension](../knowledge-cards/objects/layer-extension.md)
# Required Diagrams
- [Device / Queue / Command 图](../../assets/diagrams/device-command-map.png)
# Checkpoint
Question: PhysicalDevice 和 Device 为什么不是同一个对象？
Pass signals: 前者是枚举/查询候选；后者是启用能力后的逻辑环境；Queue 来自 Device。
# Completion
用户能复述 Instance → PhysicalDevice 查询 → Device → Queue。
# Transition
有了 Queue，下一步看 CPU 怎样组织一批未来 GPU 工作并交给它。
