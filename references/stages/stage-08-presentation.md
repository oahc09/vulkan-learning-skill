---
id: stage-08-presentation
title: 结果如何显示
order: 8
previous: stage-07-synchronization
next: stage-09-vulkan14-modern
estimated_minutes: 12
---
# Learning Goal
解释 Surface、Swapchain、图像轮换以及 Acquire/Render/Present 同步。
# Position in the Main Flow
`Window System → Surface → [Acquire Swapchain Image → Render → Present] → Screen`
# Prerequisite Recall
- Semaphore 衔接 GPU 操作；Image 作为 attachment 输出。
# Opening Question
Context: 画家完成一张画后，还得把画交给展厅；画家不能决定展厅何时取画、何时换展。
Question: GPU 写好 Image 后，为什么不能直接命令屏幕立刻显示它？
Think time: 建议思考 20 秒，从“窗口系统也在管理图像和刷新”来想。
Hint 1: 屏幕与窗口不完全归 Vulkan 应用独占。
Hint 2: 需要 Surface 连接窗口系统，再由 Swapchain 轮换可呈现图像。
Reveal: WSI 负责把 Vulkan 渲染与平台窗口系统衔接；应用通过 Swapchain 借用和归还可呈现 Image。
Bridge: 建立 `Window System → Surface → Swapchain → Present`。
# Socratic Flow
## Q1
Context: 去影院前要先知道是哪块银幕，以及当前设备能否向它输出。
Question: Vulkan 用什么对象代表目标窗口，并查询 GPU/Queue 是否支持向它呈现？
Think time: 建议思考 20 秒，名字里有 Surface。
Hint 1: 它是窗口系统接口，不保存画面像素。
Hint 2: 答案是 VkSurfaceKHR。
Reveal: Surface 代表呈现目标并提供能力、格式和 present mode 查询上下文。
Bridge: 接到 `Window System → Surface`，再创建与它匹配的 Swapchain。
Expected directions: Surface 与能力/格式/present mode 查询。 If partial: 区分 Surface 和 Image。 If misconception: Surface 不含像素。
## Q2
Context: 一张画正在展出时，画家最好在另一张画布上继续工作，而不是抢回正在展示的画。
Question: 为什么 Swapchain 要提供一组轮换 Image，而不是让应用永远写同一张？
Think time: 建议思考 20 秒，想想渲染和显示能否并行。
Hint 1: 显示系统可能仍在读取上一张图。
Hint 2: Acquire 借出可用图像，Present 把完成图像归还。
Reveal: Swapchain 管理可呈现图像的可用性、轮换和生命周期，让渲染与显示安全衔接。
Bridge: 接到 `Acquire Image → Render → Present`。
Expected directions: 显示与渲染并行、生命周期协调。 If partial: 追问谁管理可用性。 If misconception: Swapchain 不只是多个 framebuffer。
## Q3
Context: 借画布和归还成品各有一次交接；任何一方抢先都会看到半成品或覆盖正在显示的内容。
Question: Acquire、Render、Present 之间的两次同步分别保证什么？
Think time: 建议思考 20 秒，按“先可用、后完成”回答。
Hint 1: 渲染必须等待图像可用。
Hint 2: Present 必须等待渲染完成。
Reveal: Acquire signal 图像可用；渲染提交等待它并 signal 完成；Present 等待完成信号后交付图像。
Bridge: 完成 Acquire / Render / Present 时序图。
Expected directions: acquire signal、submit waits/signals、present waits。 If partial: 画时间线。 If misconception: Present 不隐式等待所有 GPU 工作。
# Reveal Rules
按窗口接口→能力选择→图像轮换→同步时序揭示；平台创建差异不展开。
# Required Cards
- [VkSurfaceKHR](../knowledge-cards/objects/vk-surface-khr.md)
- [VkSwapchainKHR](../knowledge-cards/objects/vk-swapchain-khr.md)
- [Swapchain Image](../knowledge-cards/objects/swapchain-image.md)
- [Present Mode](../knowledge-cards/objects/present-mode.md)
- [Acquire / Present](../knowledge-cards/objects/acquire-present.md)
- [呈现流程](../knowledge-cards/flows/presentation-flow.md)
# Required Diagrams
- [Acquire / Render / Present 时序](../../assets/diagrams/presentation-timeline.png)
# Checkpoint
Question: Acquire、Render、Present 三步为什么需要同步？
Pass signals: 图像先可用；渲染后才能交付；应用与呈现引擎轮流使用。
# Completion
用户能复述 Surface → Swapchain → Acquire → Render → Present。
# Transition
完整一帧已经闭环；最后回顾哪些是 Vulkan 1.4 Core 主线，哪些只是未来扩展方向。
