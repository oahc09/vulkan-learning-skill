---
id: stage-00-why-vulkan
title: 为什么需要 Vulkan
order: 0
previous: none
next: stage-01-rendering-flow
estimated_minutes: 8
---
# Learning Goal
解释 Vulkan 为何把更多决策交给应用，以及复杂度换来的可预测性。
# Position in the Main Flow
`Application → [规划 GPU 工作的方式] → GPU`
# Prerequisite Recall
- 无；从 CPU 程序不能直接跨厂商驱动 GPU 开始。
# Opening Question
Context: 想象你写了一张中文菜谱，却要让来自不同国家、只懂各自语言的厨师都照着做。CPU 程序和不同厂商 GPU 也有类似隔阂。
Question: 先大胆猜一下：应用为什么不能直接对任意 GPU 说“画个三角形”就完事？
Think time: 建议思考 20 秒，不用担心术语，说出直觉就行。
Hint 1: 不同 GPU 的指令和能力并不完全相同，中间需要一位“翻译兼协调员”。
Hint 2: 这位协调员是驱动；想想驱动除了翻译，还要不要替应用决定资源和执行顺序。
Reveal: 应用需要图形 API 提供统一语言，再由驱动映射到具体 GPU；它不能直接跨厂商操控硬件。
Bridge: 先建立 `Application → API/Driver → GPU`，再追问这些决策应该由谁提前完成。
# Socratic Flow
## Q1
Context: 手机型号不同，系统也要用统一接口屏蔽硬件差异；显卡世界同样五花八门。
Question: 你觉得不同厂商 GPU 会讲完全相同的“机器语言”吗？
Think time: 建议思考 20 秒，答案可以很朴素。
Hint 1: 想想同一个游戏为什么能在不同品牌显卡上运行。
Hint 2: 在“完全相同”和“需要驱动翻译”中选一个更合理的。
Reveal: 不同实现的指令与能力不同，API 提供共同模型，驱动负责适配具体硬件。
Bridge: 接回 `Application → API/Driver → GPU`，引出驱动运行时还要做多少决策。
Expected directions: 需要统一接口和驱动翻译。 If partial: 追问共同语言由谁提供。 If misconception: 句柄和 API 不会消除硬件差异。
## Q2
Context: 如果厨师每做一道菜都临时猜食材在哪、先做哪一步，厨房会忙乱又难估时。
Question: 驱动若在每次绘制时临时猜资源、状态和先后顺序，CPU 工作会更稳定还是更难预测？
Think time: 建议思考 20 秒，先说“稳定/难预测”再解释。
Hint 1: 这些猜测会在程序正在运行时反复发生。
Hint 2: 临时工作越多，CPU 花费和并行准备越容易波动。
Reveal: 运行时猜测会增加 CPU 开销并降低可预测性，也让应用更难提前并行准备工作。
Bridge: 把决策从运行时前移到应用规划阶段，这就是显式控制的动机。
Expected directions: CPU 开销、不可预测、难并行。 If partial: 追问何时准备更合适。 If misconception: 不承诺 Vulkan 无条件更快。
## Q3
Context: 把自动挡换成手动挡，驾驶者得到更多控制，也必须自己换挡并判断时机。
Question: Vulkan 把更多规划交给应用后，应用会付出什么代价？
Think time: 建议思考 20 秒，可以从“要管的事情变多了吗”开始。
Hint 1: 驱动少做的工作并没有凭空消失。
Hint 2: 资源生命周期、命令组织和同步正确性需要由谁承担？
Reveal: 应用要管理更多对象、生命周期和同步责任，以换取更细粒度且更可预测的控制。
Bridge: 读取 Explicit Control 卡，再回到一帧需要规划哪些环节。
Expected directions: 更多对象、生命周期、同步责任。 If partial: 追问正确性由谁保证。 If misconception: 复杂不是目标。
# Reveal Rules
首次“不知道”只给 Hint；第二次仍无法回答才揭示。揭示后读取 explicit-control 卡并接回应用→GPU 主线。
# Required Cards
- [Explicit Control](../knowledge-cards/concepts/explicit-control.md)
# Required Diagrams
- [核心对象关系总图](../../assets/diagrams/core-object-map.png)
# Misconceptions to Detect
- Vulkan 只是“更快的 OpenGL”。
- 显式控制意味着绕过驱动。
# Checkpoint
Question: Vulkan 为什么复杂，它用复杂度换来了什么？
Pass signals: 应用承担更多明确规划；减少驱动猜测；获得更可预测控制。
# Completion
用户能表达“驱动仍存在，但应用预先明确资源、工作与同步”。
# Transition
既然应用要明确计划，下一步先看一帧到底要计划哪些环节。
