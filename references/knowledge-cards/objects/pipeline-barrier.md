---
id: pipeline-barrier
type: object
stage: stage-07-synchronization
coverage: required
api_status: core-concept
---
# Pipeline / Memory Barrier
- 一句话：在命令流中建立执行依赖、内存可见性和必要资源状态转换。
- 为什么存在：GPU 阶段并行且缓存存在，先执行不自动等于后续可见。
- 一帧位置：同一 Queue 命令之间或资源交接点。
- 负责：限定 producer/consumer stage 与 access；Image barrier 还可处理 layout/ownership。
- 不负责：让 Host 等待整个提交或替代跨 Queue Semaphore。
- 关系：由 VkDependencyInfo 聚合，使用 StageMask2/AccessMask2。
- 心智模型：明确“谁的什么访问，何时对谁可见”。
- Vulkan 1.4：Synchronization2 为 Core。
- 检查：只有执行顺序为何仍可能读不到新数据？
