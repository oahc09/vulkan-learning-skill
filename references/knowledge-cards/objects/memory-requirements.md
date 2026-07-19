---
id: memory-requirements
type: object
stage: stage-05-resource-model
coverage: required
api_status: core
---
# Memory Requirements
- 一句话：资源对分配大小、对齐和可用内存类型的约束。
- 为什么存在：实现布局与硬件约束不能由应用凭空假设。
- 一帧位置：资源创建与内存绑定之间。
- 负责：描述可绑定存储条件；不负责：执行分配或绑定。
- 关系：从 Buffer/Image 查询；用于选择 VkDeviceMemory。
- 心智模型：资源的“地基规范”，不是内存本身。
- Vulkan 1.4：Core；现代查询使用 requirements2 体系。
- 检查：为什么分配前必须读取 requirements？
