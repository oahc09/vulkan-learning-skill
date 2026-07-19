---
id: vk-rendering-info
type: object
stage: stage-04-pipeline
coverage: required
api_status: core-1.3+
---
# VkRenderingInfo / VkRenderingAttachmentInfo
- 一句话：在 Dynamic Rendering 开始时描述当前渲染范围和附件。
- 为什么存在：无需预建 RenderPass/Framebuffer 即可明确本次附件连接。
- 一帧位置：CommandBuffer 内 Begin Rendering 与 Draw 周围。
- 负责：本次 rendering instance 的附件、范围等；不负责：创建 Image、Pipeline 或同步。
- 关系：引用 ImageView；与兼容 Pipeline 配合。
- 心智模型：当前渲染会话的附件清单，不是资源所有者。
- Vulkan 1.4：Core（1.3 晋升）。
- 检查：Dynamic Rendering 是否自动创建颜色图像？
