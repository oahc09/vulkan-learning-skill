---
id: vk-descriptor-pool
type: object
stage: stage-06-descriptor-model
coverage: required
api_status: core
---
# VkDescriptorPool
- 一句话：为 DescriptorSet 及其 descriptor 存储提供分配域。
- 为什么存在：descriptor 存储需要可批量管理的设备资源。
- 一帧位置：Set 分配与更新之前。
- 负责：分配/释放或整体重置 Set；不负责：描述 shader 接口或自动填写资源。
- 关系：由 Device 创建；按 SetLayout 分配 DescriptorSet。
- 心智模型：表单仓库，不是表单内容。
- Vulkan 1.4：Core。
- 检查：DescriptorPool 会直接绑定到 Pipeline 吗？
