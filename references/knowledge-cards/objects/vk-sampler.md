---
id: vk-sampler
type: object
stage: stage-05-resource-model
coverage: required
api_status: core
---
# VkSampler
- 一句话：描述 shader 采样图像时的过滤、寻址和相关规则。
- 为什么存在：像素存储与“如何读取连续纹理坐标”是不同问题。
- 一帧位置：Shader 通过 descriptor 读取 sampled image 时。
- 负责：采样规则；不负责：保存像素或选择 Image 子资源。
- 关系：常与 ImageView 一起绑定给 Shader。
- 心智模型：阅读方式，不是纹理数据。
- Vulkan 1.4：Core。
- 检查：Sampler 与 ImageView 分别回答什么？
