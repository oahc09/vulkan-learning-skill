---
id: quiz-stage-09-vulkan14-modern
stage: stage-09-vulkan14-modern
level: 0
---
## R1（回忆）
Question: 列出 Foundation 主线中的三个现代 Core 机制及其进入 Core 的版本。
Expected: Dynamic Rendering（1.3）、Synchronization2（1.3）、Timeline Semaphore（1.2）。
If-wrong: 复习 [Dynamic Rendering 演进](../knowledge-cards/evolution/dynamic-rendering-evolution.md)。

## R2（理解）
Question: 为什么传统 Render Pass 不再是默认教学主线？
Expected: Dynamic Rendering 让渲染目标信息在命令录制时动态给出，省去 RenderPass/Framebuffer 的预创建耦合。
If-wrong: 复习 dynamic-rendering-evolution 卡。

## R3（应用）
Question: 同学把 Mesh Shader 和 Ray Tracing 说成“Vulkan 1.4 Core”，怎么纠正？
Expected: 两者是扩展（VK_EXT_mesh_shader 与 KHR Ray Tracing 体系），不是 Vulkan 1.4 Core；Core 状态要以规范标注为准。
If-wrong: 复习 [Extension Roadmap](../knowledge-cards/evolution/extension-roadmap.md)。
