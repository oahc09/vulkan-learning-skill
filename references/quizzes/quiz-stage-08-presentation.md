---
id: quiz-stage-08-presentation
stage: stage-08-presentation
level: 0
---
## R1（回忆）
Question: Surface 和 Swapchain 分别是什么？
Expected: Surface 是窗口与 Vulkan 的抽象连接点（VK_KHR_surface）；Swapchain 是一组可轮换呈现图像的管理器（VK_KHR_swapchain）。
If-wrong: 复习 [VkSurfaceKHR](../knowledge-cards/objects/vk-surface-khr.md) 与 [VkSwapchainKHR](../knowledge-cards/objects/vk-swapchain-khr.md)。

## R2（理解）
Question: 为什么 Present 前必须 acquire 一张图像？
Expected: Swapchain 图像被呈现系统与应用轮流使用，acquire 拿到当前可渲染的那张，避免与显示中的图像冲突。
If-wrong: 复习 [Acquire / Present](../knowledge-cards/objects/acquire-present.md)。

## R3（应用）
Question: FIFO Present Mode 下，Present 与渲染之间靠什么同步？
Expected: acquire 信号量与 present 信号量衔接渲染与呈现节奏，帧率被垂直同步约束。
If-wrong: 复习 [Present Mode](../knowledge-cards/objects/present-mode.md) 与 [呈现流程](../knowledge-cards/flows/presentation-flow.md)。
