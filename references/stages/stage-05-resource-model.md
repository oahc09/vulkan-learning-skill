---
id: stage-05-resource-model
title: GPU 数据模型
order: 5
previous: stage-04-pipeline
next: stage-06-descriptor-model
estimated_minutes: 14
---
# Learning Goal
解释内存与资源分离，以及 Buffer/Image/View/Sampler 的职责边界。
# Position in the Main Flow
`[Memory ↔ Buffer/Image → View/Sampler] → Descriptor/Attachment → Pipeline`
# Prerequisite Recall
- Pipeline 加工输入并写入 rendering attachment。
# Opening Question
Context: 一块土地、建在上面的房子、看向房间的窗户，以及观察时使用的镜头，分别解决不同问题；GPU 资源也分层。
Question: 创建一张 Image，是否就等于同时拥有存储、观察方式和采样规则？
Think time: 建议思考 20 秒，先猜“是/不是”。
Hint 1: Image 描述资源，但实际存储来自 Memory。
Hint 2: ImageView 负责怎么看，Sampler 负责怎么采样。
Reveal: Vulkan 将存储、资源身份、视图解释和采样规则拆成不同对象，以便独立组合和管理。
Bridge: 建立 `Memory → Buffer/Image → View/Sampler`。
# Socratic Flow
## Q1
Context: 同一块土地可以建不同用途的建筑，但土地面积和地基要求必须先匹配。
Question: GPU 的“存储空间”和“Buffer/Image 资源用途”应该是同一个对象吗？
Think time: 建议思考 20 秒，用土地和建筑类比回答。
Hint 1: VkDeviceMemory 提供存储，Buffer/Image 描述资源。
Hint 2: 先查询 Memory Requirements，再分配并绑定合适内存。
Reveal: 资源对象与内存分离；requirements 说明大小、对齐和可用内存类型，绑定后资源才有存储。
Bridge: 接到 `查询需求 → 分配 Memory → 绑定 Resource`。
Expected directions: Memory 与资源对象分离。 If partial: 追问 requirements。 If misconception: Buffer/Image 不自带可假设内存。
## Q2
Context: 一卷连续纸带和一本按页、章节、尺寸组织的相册，都能存信息，但访问方式不同。
Question: Buffer 和 Image，哪个更像线性纸带，哪个更像有格式和层级的相册？
Think time: 建议思考 20 秒，做一次配对。
Hint 1: 顶点等线性字节常放 Buffer。
Hint 2: 纹理和附件需要维度、格式、mip/layer 与 layout，因此使用 Image。
Reveal: Buffer 表达线性字节范围；Image 表达具有格式、维度和子资源结构的图像。
Bridge: 接回一帧中的输入数据和颜色附件。
Expected directions: 线性字节 vs 维度/格式/布局子资源。 If partial: 追问纹理与顶点。 If misconception: Image 不只是二维数组。
## Q3
Context: 同一本相册可以只打开某一页，也可以用放大镜按不同方式观察；照片本身没有复制。
Question: ImageView 和 Sampler 分别更像“打开哪一页”和“用什么方式观察”？
Think time: 建议思考 20 秒，按职责配对。
Hint 1: View 选择并解释格式和子资源范围。
Hint 2: Sampler 定义过滤和寻址规则。
Reveal: ImageView 是 Image 的观察窗口，Sampler 是 Shader 采样时的读取规则；二者都不保存像素副本。
Bridge: 接到 ImageView/Attachment 与 ImageView+Sampler/Descriptor 两条用途。
Expected directions: View 选择/解释子资源；Sampler 定义读取规则。 If partial: 追问是否复制像素。 If misconception: Sampler 不保存纹理。
# Reveal Rules
先存储，再资源，再观察/采样；每个误解用职责“不负责”纠正。
# Required Cards
- [VkDeviceMemory](../knowledge-cards/objects/vk-device-memory.md)
- [Memory Requirements](../knowledge-cards/objects/memory-requirements.md)
- [VkBuffer](../knowledge-cards/objects/vk-buffer.md)
- [VkBufferView](../knowledge-cards/objects/vk-buffer-view.md)
- [VkImage](../knowledge-cards/objects/vk-image.md)
- [VkImageView](../knowledge-cards/objects/vk-image-view.md)
- [VkSampler](../knowledge-cards/objects/vk-sampler.md)
# Required Diagrams
- [Memory / Resource / Descriptor 图](../../assets/diagrams/resource-descriptor-map.png)
# Checkpoint
Question: Image、ImageView 和 Sampler 分别解决什么问题？
Pass signals: 图像资源；子资源/格式解释；采样规则。
# Completion
用户能区分 Memory、Resource、View 与 Sampler，知道 View 不复制数据。
# Transition
资源已经准备好；下一步看 Shader 的声明如何连接到这些具体资源。
