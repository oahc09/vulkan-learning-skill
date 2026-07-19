---
id: vk-image
type: object
stage: stage-05-resource-model
coverage: required
api_status: core
---
# VkImage
- 一句话：按维度、格式、mip/layer 与用途组织的图像资源。
- 为什么存在：纹理、附件和传输图像需要实现可优化的非线性布局模型。
- 一帧位置：资源输入或渲染输出。
- 负责：图像资源身份、布局与子资源；不负责：自身就是内存、视图或采样规则。
- 关系：绑定 DeviceMemory；由 ImageView 解释；可与 Sampler 配合。
- 心智模型：图像资源本体，不等于可直接给 shader 的“纹理”。
- Vulkan 1.4：Core。
- 检查：Image 为什么通常还需要 ImageView？
