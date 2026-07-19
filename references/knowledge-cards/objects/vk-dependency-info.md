---
id: vk-dependency-info
type: object
stage: stage-07-synchronization
coverage: required
api_status: core-1.3+
---
# VkDependencyInfo
- 一句话：聚合 memory、buffer、image barriers 的现代依赖描述。
- 为什么存在：统一表达执行范围、访问范围与资源状态转换。
- 一帧位置：CommandBuffer 中生产者与消费者访问之间。
- 负责：描述依赖；不负责：成为可持久等待的同步对象。
- 关系：传给 pipeline barrier2/event2 等；包含具体 barrier。
- 心智模型：依赖说明书，不是 Fence/Semaphore。
- Vulkan 1.4：Core（Synchronization2，1.3 晋升）。
- 检查：DependencyInfo 为何没有“是否已完成”状态？
