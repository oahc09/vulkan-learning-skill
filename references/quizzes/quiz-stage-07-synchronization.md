---
id: quiz-stage-07-synchronization
stage: stage-07-synchronization
level: 0
---
## R1（回忆）
Question: Fence、Semaphore、Barrier 分别解决谁和谁之间的依赖？
Expected: Fence 是 GPU 完成通知 CPU；Semaphore 是 GPU 内部提交之间（含队列间）的衔接；Barrier 是单次提交内资源访问的执行与内存依赖。
If-wrong: 复习 [VkFence](../knowledge-cards/objects/vk-fence.md) 与 [Pipeline Barrier](../knowledge-cards/objects/pipeline-barrier.md)。

## R2（理解）
Question: Timeline Semaphore 相比二值 Semaphore 强在哪？
Expected: 用 64 位时间线值表达进度，可 wait/signal 到任意值，支持更细的 CPU/GPU 与多队列协调。
If-wrong: 复习 [Timeline Semaphore](../knowledge-cards/objects/timeline-semaphore.md)。

## R3（应用）
Question: Synchronization2 中描述一次依赖要给出哪些关键信息？
Expected: DependencyInfo 内的内存 Barrier：源/目标 StageMask2 与 AccessMask2，表达谁先完成、谁后访问、内存可见性。
If-wrong: 复习 [VkDependencyInfo](../knowledge-cards/objects/vk-dependency-info.md)。
