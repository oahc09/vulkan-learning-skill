---
id: vk-image-view
type: object
stage: stage-05-resource-model
coverage: required
api_status: core
---
# VkImageView
- 一句话：选择并解释 Image 的格式、维度和子资源范围。
- 为什么存在：同一 Image 可能以不同层、mip 或用途被观察。
- 一帧位置：Image 与 attachment/descriptor 之间。
- 负责：视图解释；不负责：复制像素、拥有 Image 内存或定义过滤。
- 关系：引用 Image；被 RenderingAttachment 或 Descriptor 引用。
- 心智模型：看向图像的窗口，不是图像副本。
- Vulkan 1.4：Core。
- 检查：两个 ImageView 是否必然有两份像素？
