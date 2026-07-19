---
id: present-mode
type: object
stage: stage-08-presentation
coverage: required
api_status: VK_KHR_surface
---
# Present Mode
- 一句话：描述 Swapchain 图像如何排队并与显示刷新衔接。
- 为什么存在：延迟、撕裂与队列行为有不同权衡，平台支持也不同。
- 一帧位置：Swapchain 配置与持续 Present 行为。
- 负责：呈现排队语义；不负责：控制 GPU Draw 或替代 Semaphore。
- 关系：从 Surface 查询支持；创建 Swapchain 时选择。
- 心智模型：显示交付策略，不是 Pipeline state。
- Vulkan 1.4：KHR WSI 体系。
- 检查：Present Mode 为什么不决定渲染内容？
