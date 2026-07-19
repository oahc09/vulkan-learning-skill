---
id: stage-01-rendering-flow
title: 一帧画面如何产生
order: 1
previous: stage-00-why-vulkan
next: stage-02-device-model
estimated_minutes: 8
---
# Learning Goal
不依赖 API 名称，按准备、描述、执行、呈现复述现代一帧。
# Position in the Main Flow
`[Prepare Resources → Record → Dynamic Rendering/Draw → Submit/Sync → Present]`
# Prerequisite Recall
- Vulkan 把运行时猜测变成应用预先规划。
# Opening Question
Context: 把食材变成上桌的菜，要先备料、写订单、烹饪，再交给服务员；一帧画面也不是按一下 Draw 就瞬移到屏幕。
Question: 先猜猜看：从模型数据到屏幕画面，大致需要哪几类工作？
Think time: 建议思考 20 秒，按“准备—执行—交付”的直觉回答即可。
Hint 1: 数据要先变成 GPU 能访问的资源，工作也要先写成清单。
Hint 2: 想成四段：准备数据、描述任务、GPU 绘制、交给屏幕。
Reveal: 一帧可先记成资源准备、命令描述、GPU 执行、同步呈现四层。
Bridge: 后续问题把这四层逐一接到 Vulkan 对象上。
# Socratic Flow
## Q1
Context: CPU 内存中的普通对象像散落的食材，“画一下”则像一句含糊口令；GPU 需要更明确的输入。
Question: GPU 需要的“材料”和“待办清单”应该分别是什么？
Think time: 建议思考 20 秒，先用数据和工作两类来答。
Hint 1: 顶点和纹理属于材料；绑定和绘制属于操作。
Hint 2: 材料叫 Resource，操作清单记录在 Command Buffer。
Reveal: Buffer/Image 等资源承载数据，Command Buffer 记录未来要执行的 GPU 工作。
Bridge: 接入 `准备资源 → 记录命令`，再看加工规则和输出目标。
Expected directions: 需要 GPU 资源与命令描述。 If partial: 区分数据和工作。 If misconception: Draw 不是数据上传。
## Q2
Context: 有了订单还不够，厨房还需要菜谱说明怎么加工，也需要盘子接住成品。
Question: 在 GPU 绘制里，什么像“菜谱”，什么像“接住像素的盘子”？
Think time: 建议思考 20 秒，不记得名字也可以描述职责。
Hint 1: 一个定义顶点如何变成颜色，另一个是一张 Image。
Hint 2: 前者是 Graphics Pipeline，后者是 Rendering Attachment。
Reveal: Pipeline 定义加工规则；Dynamic Rendering 指明本次颜色写入哪些 Image Attachments。
Bridge: 接入 `绑定 Pipeline/资源 → Draw → 写入 Image`。
Expected directions: Pipeline 规则与 rendering attachments。 If partial: 追问规则和目标是否同一对象。 If misconception: Pipeline 不保存图像。
## Q3
Context: 厨房把菜做好，不代表顾客已经吃到；还要确认完成并由服务员送出去。
Question: GPU 把 Image 画好后，用户会立刻看到吗？还差哪两步？
Think time: 建议思考 20 秒，想想“确认完成”和“交给显示系统”。
Hint 1: 显示系统不能在 GPU 还写图像时就拿走它。
Hint 2: 先同步确认完成，再用 Present 交付可呈现图像。
Reveal: Draw 完成后要建立同步，再由 Present 把 Swapchain Image 交给窗口系统。
Bridge: 完成 `资源 → 命令 → Pipeline/Draw → 同步 → Present` 全帧主线。
Expected directions: 提交、同步、Swapchain Present。 If partial: 追问窗口系统何时接管。 If misconception: Draw 不直接驱动屏幕扫描。
# Reveal Rules
每题只预览对象，不展开细节；形成四层模型后展示流程卡。
# Required Cards
- [一帧现代渲染流程](../knowledge-cards/flows/frame-rendering-flow.md)
# Required Diagrams
- [一帧流程图](../../assets/diagrams/frame-rendering-flow.png)
- [核心对象关系总图](../../assets/diagrams/core-object-map.png)
# Checkpoint
Question: 请按数据准备、任务描述、GPU 执行、图像呈现四层复述一帧。
Pass signals: Resource；Command/Pipeline/Draw；Queue/Sync；Swapchain/Present。
# Completion
用户能按正确顺序表达四层，不要求对象名齐全。
# Transition
主线已经有了；接下来先弄清应用如何找到 GPU 并取得工作入口。
