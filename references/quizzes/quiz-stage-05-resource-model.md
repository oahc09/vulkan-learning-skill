---
id: quiz-stage-05-resource-model
stage: stage-05-resource-model
level: 0
---
## R1（回忆）
Question: Buffer/Image 与 DeviceMemory 是什么关系？
Expected: Buffer/Image 是资源对象，必须绑定 DeviceMemory 才有实际存储；资源不等于内存。
If-wrong: 复习 [VkDeviceMemory](../knowledge-cards/objects/vk-device-memory.md)。

## R2（理解）
Question: ImageView 会复制 Image 的数据吗？
Expected: 不会。View 是对 Image 某一方面（格式、层级、范围）的解读方式，不复制数据。
If-wrong: 复习 [VkImageView](../knowledge-cards/objects/vk-image-view.md)。

## R3（应用）
Question: 采样纹理时 Sampler 和 ImageView 各解决什么问题？
Expected: ImageView 选定要读的图像数据视图；Sampler 定义读取时的过滤与寻址规则，两者配合。
If-wrong: 复习 [VkSampler](../knowledge-cards/objects/vk-sampler.md)。
