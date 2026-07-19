---
id: vk-fence
type: object
stage: stage-07-synchronization
coverage: required
api_status: core
---
# VkFence
- 一句话：让 Host 观察某次 Queue 工作是否完成的同步对象。
- 为什么存在：CPU 需要知道何时可复用或读取与 GPU 工作相关的资源。
- 一帧位置：提交之后的 CPU/GPU 边界。
- 负责：Host 等待/查询完成；不负责：建立 GPU 流水线内存依赖或在 Queue 间直接等待。
- 关系：可随 Queue submit 被 signal；Host 查询/等待。
- 心智模型：GPU 给 CPU 的完成回执。
- Vulkan 1.4：Core。
- 检查：Fence 为什么不能替代 image barrier？
