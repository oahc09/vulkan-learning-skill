---
id: vk-surface-khr
type: object
stage: stage-08-presentation
coverage: required
api_status: VK_KHR_surface
---
# VkSurfaceKHR
- 一句话：Vulkan 与平台窗口/显示目标之间的抽象连接。
- 为什么存在：窗口系统由平台管理，Vulkan 需要统一查询呈现支持与能力。
- 一帧位置：Swapchain 创建和呈现路径之前。
- 负责：代表呈现目标并提供查询上下文；不负责：包含可渲染图像或执行 Present。
- 关系：由平台 Surface 扩展创建；与 PhysicalDevice/Queue 查询 Present 支持；供 Swapchain 使用。
- 心智模型：窗口系统接口，不是屏幕图像。
- Vulkan 1.4：`VK_KHR_surface`，非 Core。
- 检查：有 Surface 为什么还需要 Swapchain？
