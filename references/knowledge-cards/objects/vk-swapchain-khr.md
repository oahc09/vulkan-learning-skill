---
id: vk-swapchain-khr
type: object
stage: stage-08-presentation
coverage: required
api_status: VK_KHR_swapchain
---
# VkSwapchainKHR
- 一句话：管理一组可呈现图像的获取、轮换与呈现生命周期。
- 为什么存在：应用渲染节奏必须与窗口系统的图像可用和显示节奏协调。
- 一帧位置：Acquire 与 Present 两端包围渲染。
- 负责：提供/轮换 Swapchain Images；不负责：自动绘制、同步或等同多个 Framebuffer。
- 关系：针对 Surface 创建；Image 被获取后渲染，再由 Queue Present。
- 心智模型：可呈现图像队列的生命周期管理器。
- Vulkan 1.4：`VK_KHR_swapchain`，非 Core。
- 检查：为什么应用不能总写同一张屏幕图像？
