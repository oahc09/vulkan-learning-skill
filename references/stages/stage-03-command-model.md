---
id: stage-03-command-model
title: 如何组织 GPU 工作
order: 3
previous: stage-02-device-model
next: stage-04-pipeline
estimated_minutes: 12
---
# Learning Goal
区分 CPU 录制、Queue 提交与 GPU 执行，理解命令对象层级。
# Position in the Main Flow
`Resources → [CommandPool → CommandBuffer → SubmitInfo2 → Queue] → GPU`
# Prerequisite Recall
- Device 提供对象环境；Queue 是工作提交入口。
# Opening Question
Context: 快递员若每收到一件小包裹就单独跑一趟，会浪费大量往返；CPU 与 GPU 也适合把工作先整理再交付。
Question: 为什么不让 GPU 每收到一个小动作就立刻执行，而要先把工作录成一批？
Think time: 建议思考 20 秒，从“批量、异步、可并行准备”里挑一个方向。
Hint 1: CPU 和 GPU 可以各自继续工作，不必一步一停。
Hint 2: 先记录完整清单，再一次提交给 Queue。
Reveal: Vulkan 将工作先记录进 Command Buffer，再批量提交给 Queue，让记录与异步执行分离。
Bridge: 建立 `Record → Submit → Execute` 主线。
# Socratic Flow
## Q1
Context: 写待办清单时，写下“洗衣服”并不代表衣服已经洗好。
Question: CPU 录制 Command Buffer 时，GPU 已经在执行这些命令了吗？
Think time: 建议思考 20 秒，区分“写计划”和“做事情”。
Hint 1: 录制发生在 CPU 侧。
Hint 2: 只有提交到 Queue 后，GPU 才会在未来执行。
Reveal: Command Buffer 是未来 GPU 工作清单；录制不等于执行。
Bridge: 接到 `Record Command Buffer → Submit Queue`。
Expected directions: 录制与执行分离。 If partial: 追问谁在何时消费。 If misconception: 录制不是执行。
## Q2
Context: 文档系统里有文件仓库、可交付主文档，以及能被主文档引用的章节。
Question: CommandPool、Primary 和 Secondary Command Buffer 分别对应哪一层？
Think time: 建议思考 20 秒，按“仓库—主文档—章节”配对。
Hint 1: Pool 负责分配；Primary 是可提交顶层；Secondary 是组合片段。
Hint 2: Queue 直接提交的是 Primary，不是 Pool。
Reveal: CommandPool 是分配域，Primary 形成可提交序列，Secondary 由 Primary 执行以便组合和并行录制。
Bridge: 接到 `Pool 分配 → Buffer 录制 → Primary 提交`。
Expected directions: 分配域、可提交顶层、可组合片段。 If partial: 追问谁直接提交。 If misconception: Pool 不提交。
## Q3
Context: 把任务交给执行窗口时，需要一张封面清单，说明带了哪些工作、要等谁、完成后通知谁。
Question: 在 Vulkan 1.4 现代路径中，谁来描述这一批提交内容和同步条件？
Think time: 建议思考 20 秒，不记名字可先答“提交清单”。
Hint 1: 名称以 SubmitInfo 结尾，现代版本带数字 2。
Hint 2: 它是 VkSubmitInfo2，并交给 vkQueueSubmit2。
Reveal: VkSubmitInfo2 组合 Command Buffer 与等待/信号信息，Queue 接收后安排异步执行。
Bridge: 完成 `Record → VkSubmitInfo2 → Queue → Execute`。
Expected directions: VkSubmitInfo2/vkQueueSubmit2。 If partial: 区分提交描述与命令内容。 If misconception: Queue 不录制。
# Reveal Rules
坚持 Record → Submit → Execute；旧 VkSubmitInfo 仅一句历史提示。
# Required Cards
- [VkCommandPool](../knowledge-cards/objects/vk-command-pool.md)
- [VkCommandBuffer](../knowledge-cards/objects/vk-command-buffer.md)
- [Primary / Secondary](../knowledge-cards/objects/primary-secondary.md)
- [VkSubmitInfo2](../knowledge-cards/objects/vk-submit-info2.md)
- [VkQueue](../knowledge-cards/objects/vk-queue.md)
- [命令提交流程](../knowledge-cards/flows/command-submit-flow.md)
# Required Diagrams
- [Device / Queue / Command 图](../../assets/diagrams/device-command-map.png)
# Checkpoint
Question: 录制、提交和执行分别发生在哪里？
Pass signals: CPU 录制；Queue 接收提交；GPU 异步执行。
# Completion
用户能用自己的话描述 Record → Submit → Execute。
# Transition
任务已经能到达 GPU；下一步看 Draw 依据什么规则把输入变成像素。
