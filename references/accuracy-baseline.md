# Vulkan 1.4 Accuracy Baseline

## 教学基线

- Vulkan 1.4 Core 主线使用 Dynamic Rendering、Synchronization2 和 Timeline Semaphore；它们分别在 Vulkan 1.3、1.3、1.2 晋升 Core，因而属于 Vulkan 1.4 Core。
- `vkQueueSubmit2` / `VkSubmitInfo2` 与 `VkDependencyInfo` 是现代提交和依赖表达主线；旧 `VkSubmitInfo` 与旧 barrier 仅作历史背景。
- Descriptor Indexing 在 Vulkan 1.2 Core；Descriptor Buffer 仍是 `VK_EXT_descriptor_buffer`，属于非 Core 扩展能力。
- Mesh Shader 使用 `VK_EXT_mesh_shader`；Ray Tracing 主要使用 `VK_KHR_acceleration_structure`、`VK_KHR_ray_tracing_pipeline`、`VK_KHR_ray_query` 等扩展，均不表述为 Vulkan 1.4 Core。
- WSI 中 `VkSurfaceKHR`、`VkSwapchainKHR` 与 Present 仍由 KHR 扩展体系提供；不能因它们是常见桌面主线就称为 Core。
- Vulkan 1.4 新晋升内容不等于本 Foundation 首轮都要教授；课程只保留理解一帧所需内容。

## 核验优先级

1. [Vulkan latest specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html)
2. [Vulkan 1.4 core revisions](https://docs.vulkan.org/spec/latest/appendices/versions.html#versions-1.4)
3. [Vulkan Documentation Project](https://docs.vulkan.org/spec/latest/)

发现冲突时先修正卡片的 `api_status` 与正文，再修正覆盖索引和 Stage 用语。
