---
id: stage-12-frames-in-flight
title: Frame in Flight
order: 12
previous: stage-11-pools
next: stage-13-validation-mindset
estimated_minutes: 12
---
# Learning Goal
理解 CPU 与 GPU 并行推进时"在飞的帧"，以及 Fence 如何界定"可以安全复用/销毁"的边界。
# Position in the Main Flow
`CPU: record frame N+1 → submit | GPU: execute frame N → Fence`
# Prerequisite Recall
- Fence 是 GPU 完成通知 CPU 的同步原语。
- Pool 的 reset 时机依赖"确认 GPU 完成"。
- Swapchain 图像按 acquire/present 轮换。
# Opening Question
Context: 厨师炒菜不必等客人吃完上一盘才做下一盘，流水线才有吞吐。CPU 录命令和 GPU 执行命令也是两条流水线。
Question: 如果 CPU 录制第 3 帧时，GPU 还在画第 1 帧，CPU 此时能不能动第 1 帧用过的命令缓冲和资源？
Think time: 建议思考 20 秒，想想"两条流水线"各自走到哪了。
Hint 1: GPU 手里还攥着第 1 帧的命令清单。
Hint 2: 动它之前，需要 GPU 亲口说"我做完了"。
Reveal: 不能。CPU 必须等第 1 帧的 Fence 发出完成信号，才能复用它的命令缓冲等资源；这就是"在飞的帧"必须被管理的根本原因。
Bridge: 建立"帧在飞 → 完成要确认 → 确认后才能复用"的模型。
# Socratic Flow
## Q1
Context: 洗车房有三个工位，车流水般进出；但每个工位的海绵用完得清洗后才能给下一辆车。
Question: 如果每帧都用自己的 CommandBuffer 和描述符集合，CPU 为什么要为"几帧在飞"准备几套而不是一套？
Think time: 建议思考 20 秒，想想一套工具被两辆车同时用会怎样。
Hint 1: CPU 录下一帧时，上一帧可能还在 GPU 手里。
Hint 2: 每套资源对应一个"在飞"槽位，Fence 一帧一个。
Reveal: N 个在飞帧配 N 套每帧资源（命令缓冲、描述符、统一缓冲区），互不干扰地轮转；一套资源就必须每帧等 GPU 完成，并行度归零。
Bridge: 接到"在飞帧数 = 每帧资源套数 = Fence 数"。
Expected directions: 多套资源轮转、Fence 配对。 If partial: 追问一套资源会损失什么。 If misconception: 指出不是"越多越好"，每套都占显存。
## Q2
Context: 回收站清空：你不会在同事还引用着文档时把它从共享盘删掉。
Question: CPU 怎么知道"第 1 帧的 GPU 工作真的全部结束了"？
Think time: 建议思考 20 秒，哪个同步原语是"GPU → CPU"方向的。
Hint 1: Semaphore 是 GPU 内部衔接，CPU 等它不合适。
Hint 2: 提交时挂一个 Fence，之后 vkWaitForFences 等。
Reveal: 提交帧时附带 Fence，CPU 之后等待该 Fence 变为完成信号；Fence 是"GPU 做完了这批工作"的收据。
Bridge: 完成"提交挂 Fence → 等待 → 安全复用"的循环。
Expected directions: Fence 作为完成收据。 If partial: 对比 Semaphore 方向。 If misconception: 纠正"提交函数返回就等于执行完"。
## Q3
Context: 换轮胎必须先把车顶起来再卸螺丝；顺序反了车会砸下来。
Question: 把"等待上一帧 Fence"放进每帧循环的哪个位置？放在 acquire 图像之前还是 present 之后？
Think time: 建议思考 20 秒，想想复用动作最早可以发生在哪一步之后。
Hint 1: 复用的前提在帧开始时就该满足，而不是帧结束时。
Hint 2: 帧开头等上一帧的 Fence，确认后才动上一帧的东西。
Reveal: 每帧开始时（acquire 之前或之后皆可，常见在提交前必须完成）等待上一帧的同槽位 Fence，确认后 reset 命令池、更新缓冲区、重录命令；把等待放在循环开头，使"确认完成 → 复用"成为帧的第一个动作。
Bridge: 完成"Frame in Flight 的完整每帧循环"。
Expected directions: 帧开头等 Fence 再复用。 If partial: 用依赖顺序提醒。 If misconception: 指出等完再录会让 CPU/GPU 串行，所以要分套轮转。
# Reveal Rules
按"在飞帧 → 多套资源轮转 → Fence 收据 → 帧循环位置"揭示；一次最多展示三张卡。
# Required Cards
- [VkFence](../knowledge-cards/objects/vk-fence.md)
- [VkSemaphore](../knowledge-cards/objects/vk-semaphore.md)
- [VkCommandPool](../knowledge-cards/objects/vk-command-pool.md)
- [Acquire / Present](../knowledge-cards/objects/acquire-present.md)
- [Swapchain Image](../knowledge-cards/objects/swapchain-image.md)
# Required Diagrams
- [Fence / Semaphore / Barrier 对比](../../assets/diagrams/synchronization-map.png)
# Checkpoint
Question: "在飞的帧"为什么决定了几套每帧资源和多少个 Fence？
Pass signals: CPU 与 GPU 并行推进；每帧一套资源互不踩踏；Fence 确认后才能复用或销毁。
# Completion
用户能复述"分套轮转、Fence 确认、确认后复用"的 Frame in Flight 模型。
# Transition
契约已经清楚，但人总会写错——好在 Vulkan 提供了一位不知疲倦的检查员。下一阶段认识 Validation。
