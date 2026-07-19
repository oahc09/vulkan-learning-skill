---
id: stage-07-synchronization
title: GPU 同步模型
order: 7
previous: stage-06-descriptor-model
next: stage-08-presentation
estimated_minutes: 16
---
# Learning Goal
区分 Host 完成、Queue 操作衔接、执行依赖与内存可见性。
# Position in the Main Flow
`Producer Work → [Semaphore / DependencyInfo + Barrier] → Consumer Work; Submit → Fence → CPU`
# Prerequisite Recall
- Queue 异步执行提交；资源可能被多个阶段先后访问。
# Opening Question
Context: 接力赛不仅要确定前一棒先跑完，还要真的把接力棒交到下一棒手里；GPU 数据访问同样有“顺序”和“可见”两件事。
Question: 只保证 A 比 B 先执行，B 就一定能看到 A 写入的新数据吗？
Think time: 建议思考 20 秒，先猜“能/不一定”。
Hint 1: GPU 有并行阶段和缓存。
Hint 2: 除执行顺序外，还要建立内存可见性。
Reveal: 同步必须回答谁等待谁，以及哪些写入何时对哪些读取可见。
Bridge: 先按等待者和作用域拆分 Fence、Semaphore、Barrier。
# Socratic Flow
## Q1
Context: CPU 像项目经理，需要一张“GPU 这批工作已经完成”的回执后才能安全复用资源。
Question: 哪个同步对象专门把完成状态交给 CPU 查看或等待？
Think time: 建议思考 20 秒，名字不熟也可答“CPU 完成回执”。
Hint 1: 它不是 Barrier，也不是 Queue 间接力棒。
Hint 2: 答案是 VkFence。
Reveal: Fence 随提交被 signal，让 Host 查询或等待 GPU 完成。
Bridge: 在总图中标记 `Submit → Fence → CPU`。
Expected directions: Fence。 If partial: 区分 GPU 等待。 If misconception: Barrier 不能直接给 Host 完成回执。
## Q2
Context: 两条流水线互相交接工作时，不必叫 CPU 一直盯着，只需一个 GPU 侧信号。
Question: Queue 提交或 Acquire/Present 之间，用什么对象做“GPU 接力棒”？
Think time: 建议思考 20 秒，想想信号量这个词。
Hint 1: Binary 形式表达一次等待/信号。
Hint 2: Timeline Semaphore 用递增数值表达多个进度里程碑。
Reveal: Semaphore 在 GPU 操作之间建立等待和信号；Timeline 形式用值描述长期进度。
Bridge: 标记 `GPU operation → Semaphore → GPU operation`，但它不替代资源 Barrier。
Expected directions: Semaphore，timeline 用值表达进度。 If partial: binary vs timeline。 If misconception: Semaphore 不自动涵盖所有内存访问。
## Q3
Context: 说“等前面做完”仍太含糊；更安全的交接会写清谁写了什么、谁接下来要读什么。
Question: Barrier 至少要说明哪两端的阶段和访问类型？
Think time: 建议思考 20 秒，用“生产者 → 消费者”回答即可。
Hint 1: 生产者在哪个 stage 做了哪种 write。
Hint 2: 消费者在哪个 stage 做哪种 read；Image 还可能需要 layout 转换。
Reveal: VkDependencyInfo 聚合 barriers，用 StageMask2/AccessMask2 明确生产者和消费者的执行与内存依赖。
Bridge: 标记“谁的什么访问，何时对谁可见”。
Expected directions: producer/consumer stages、access、可见性、必要 layout。 If partial: 执行与内存依赖。 If misconception: 顺序不等于可见。
## Q4
Context: 一条长路线里可以放局部路标，但路标不能替代终点回执，也不能自动协调两条独立路线。
Question: VkEvent 更适合做命令流内的局部路标，还是替代所有 Fence/Semaphore？
Think time: 建议思考 20 秒，这是个轻松的二选一。
Hint 1: Event 可以在命令流中 set/wait。
Hint 2: Host 完成用 Fence，Queue 间衔接用 Semaphore。
Reveal: Event 是细粒度命令流状态对象，不是通用锁，也不替代 Fence 或跨 Queue Semaphore。
Bridge: 回到三类核心作用域，Event 作为补充认识。
Expected directions: 命令流内细粒度 set/wait，不是通用替代。 If partial: 回到作用域。 If misconception: Event 不是 CPU mutex。
# Reveal Rules
始终先问“谁等待谁、跨什么范围、哪种访问”；旧同步名称只作历史背景。
# Required Cards
- [VkFence](../knowledge-cards/objects/vk-fence.md)
- [VkSemaphore](../knowledge-cards/objects/vk-semaphore.md)
- [Timeline Semaphore](../knowledge-cards/objects/timeline-semaphore.md)
- [VkEvent](../knowledge-cards/objects/vk-event.md)
- [VkDependencyInfo](../knowledge-cards/objects/vk-dependency-info.md)
- [Pipeline Barrier](../knowledge-cards/objects/pipeline-barrier.md)
- [Synchronization2 演进](../knowledge-cards/evolution/synchronization2-evolution.md)
# Required Diagrams
- [Fence / Semaphore / Barrier 对比](../../assets/diagrams/synchronization-map.png)
# Checkpoint
Question: Fence、Semaphore、Barrier 为什么不能互相替代？
Pass signals: Host 完成；GPU 操作衔接；阶段/访问/可见性依赖。
# Completion
用户能按等待者与作用域选择三类机制，并解释执行不等于可见。
# Transition
同步模型就位后，最后把渲染结果安全交给窗口系统显示。
