---
id: vk-command-pool
type: object
stage: stage-03-command-model
coverage: required
api_status: core
---
# VkCommandPool
- 一句话：面向某 Queue Family 管理 CommandBuffer 分配与复用的宿主。
- 为什么存在：命令存储需要高效、可批量重置的分配域。
- 一帧位置：录制命令之前。
- 负责：分配/回收 CommandBuffer；不负责：被提交或在 GPU 上执行。
- 关系：由 Device 创建，绑定 Queue Family，产生 CommandBuffer。
- 心智模型：命令内存的分配池，不是命令列表。
- Vulkan 1.4：Core。
- 检查：为什么提交的是 CommandBuffer 而不是 CommandPool？
