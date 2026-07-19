---
id: vk-event
type: object
stage: stage-07-synchronization
coverage: required
api_status: core
---
# VkEvent
- 一句话：可在命令流中设置并等待的细粒度状态对象。
- 为什么存在：允许拆分依赖的 set 与 wait 点，并可由 Host 交互（受规则约束）。
- 一帧位置：CommandBuffer 内局部同步场景。
- 负责：记录 set/reset 状态并参与依赖；不负责：替代 Queue 间 Semaphore 或 Host 完成 Fence。
- 关系：与 DependencyInfo 和命令流关联。
- 心智模型：命令流中的可观察路标，不是通用锁。
- Vulkan 1.4：Core；现代路径使用 *2 命令。
- 检查：Event 与 Semaphore 的作用域有何不同？
