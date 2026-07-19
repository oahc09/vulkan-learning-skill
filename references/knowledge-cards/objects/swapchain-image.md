---
id: swapchain-image
type: object
stage: stage-08-presentation
coverage: required
api_status: VK_KHR_swapchain
---
# Swapchain Image
- 一句话：由 Swapchain 提供、可被渲染并交给呈现引擎的 VkImage。
- 为什么存在：在应用与显示系统之间轮换可用输出目标。
- 一帧位置：Dynamic Rendering 的颜色附件与 Present 的输入。
- 负责：作为图像资源；不负责：由应用分配其来源内存或永久归应用使用。
- 关系：从 Swapchain 获取；常创建 ImageView；需正确同步和 layout。
- 心智模型：特殊来源/生命周期的 Image，不是 Framebuffer。
- Vulkan 1.4：来自 `VK_KHR_swapchain`。
- 检查：它与普通 Image 的共同点和差异是什么？
