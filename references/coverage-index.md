# Coverage Index

`required` 为基础必讲，`supporting` 为理解所需，`historical` 仅作背景，`extension` 为非 Vulkan 1.4 Core 能力。`api_status` 描述 API 归属；WSI 的 KHR 状态不等于可选教学地位。

| ID | Stage | Coverage | API status | Authority card | Status |
|---|---:|---|---|---|---|
| vk-instance | 2 | required | core | `knowledge-cards/objects/vk-instance.md` | complete |
| vk-physical-device | 2 | required | core | `knowledge-cards/objects/vk-physical-device.md` | complete |
| vk-device | 2 | required | core | `knowledge-cards/objects/vk-device.md` | complete |
| queue-family | 2 | required | core concept | `knowledge-cards/objects/queue-family.md` | complete |
| vk-queue | 2 | required | core | `knowledge-cards/objects/vk-queue.md` | complete |
| features-properties | 2 | required | core | `knowledge-cards/objects/features-properties.md` | complete |
| layer-extension | 2 | supporting | mixed | `knowledge-cards/objects/layer-extension.md` | complete |
| vk-command-pool | 3 | required | core | `knowledge-cards/objects/vk-command-pool.md` | complete |
| vk-command-buffer | 3 | required | core | `knowledge-cards/objects/vk-command-buffer.md` | complete |
| primary-secondary | 3 | required | core concept | `knowledge-cards/objects/primary-secondary.md` | complete |
| vk-submit-info2 | 3 | required | core 1.3+ | `knowledge-cards/objects/vk-submit-info2.md` | complete |
| vk-shader-module | 4 | required | core | `knowledge-cards/objects/vk-shader-module.md` | complete |
| vk-pipeline-layout | 4 | required | core | `knowledge-cards/objects/vk-pipeline-layout.md` | complete |
| vk-pipeline | 4 | required | core | `knowledge-cards/objects/vk-pipeline.md` | complete |
| vk-pipeline-cache | 4 | required | core | `knowledge-cards/objects/vk-pipeline-cache.md` | complete |
| dynamic-state | 4 | required | core concept | `knowledge-cards/objects/dynamic-state.md` | complete |
| vk-rendering-info | 4 | required | core 1.3+ | `knowledge-cards/objects/vk-rendering-info.md` | complete |
| vk-device-memory | 5 | required | core | `knowledge-cards/objects/vk-device-memory.md` | complete |
| memory-requirements | 5 | required | core | `knowledge-cards/objects/memory-requirements.md` | complete |
| vk-buffer | 5 | required | core | `knowledge-cards/objects/vk-buffer.md` | complete |
| vk-buffer-view | 5 | required | core | `knowledge-cards/objects/vk-buffer-view.md` | complete |
| vk-image | 5 | required | core | `knowledge-cards/objects/vk-image.md` | complete |
| vk-image-view | 5 | required | core | `knowledge-cards/objects/vk-image-view.md` | complete |
| vk-sampler | 5 | required | core | `knowledge-cards/objects/vk-sampler.md` | complete |
| vk-descriptor-set-layout | 6 | required | core | `knowledge-cards/objects/vk-descriptor-set-layout.md` | complete |
| vk-descriptor-pool | 6 | required | core | `knowledge-cards/objects/vk-descriptor-pool.md` | complete |
| vk-descriptor-set | 6 | required | core | `knowledge-cards/objects/vk-descriptor-set.md` | complete |
| descriptor-update | 6 | required | core concept | `knowledge-cards/objects/descriptor-update.md` | complete |
| descriptor-indexing | 6 | supporting | core 1.2+ | `knowledge-cards/objects/descriptor-indexing.md` | complete |
| descriptor-buffer | 6 | extension | VK_EXT_descriptor_buffer | `knowledge-cards/objects/descriptor-buffer.md` | complete |
| vk-fence | 7 | required | core | `knowledge-cards/objects/vk-fence.md` | complete |
| vk-semaphore | 7 | required | core | `knowledge-cards/objects/vk-semaphore.md` | complete |
| timeline-semaphore | 7 | required | core 1.2+ | `knowledge-cards/objects/timeline-semaphore.md` | complete |
| vk-event | 7 | required | core | `knowledge-cards/objects/vk-event.md` | complete |
| vk-dependency-info | 7 | required | core 1.3+ | `knowledge-cards/objects/vk-dependency-info.md` | complete |
| pipeline-barrier | 7 | required | core concept | `knowledge-cards/objects/pipeline-barrier.md` | complete |
| vk-surface-khr | 8 | required | VK_KHR_surface | `knowledge-cards/objects/vk-surface-khr.md` | complete |
| vk-swapchain-khr | 8 | required | VK_KHR_swapchain | `knowledge-cards/objects/vk-swapchain-khr.md` | complete |
| swapchain-image | 8 | required | VK_KHR_swapchain | `knowledge-cards/objects/swapchain-image.md` | complete |
| present-mode | 8 | required | VK_KHR_surface | `knowledge-cards/objects/present-mode.md` | complete |
| acquire-present | 8 | required | VK_KHR_swapchain | `knowledge-cards/objects/acquire-present.md` | complete |

说明：对象表从 Stage 2 开始是刻意安排——Stage 0（显式控制动机）与 Stage 1（一帧主线）教学对象为概念与流程卡，全部列在下方“非对象覆盖”表中，并非遗漏。

## 非对象覆盖

`Status` 含义与对象表相同，`complete` 表示卡已就绪。

| Topic | Stage | Coverage | API status | Card | Status |
|---|---:|---|---|---|---|
| GPU/Driver/Explicit Control | 0 | required | concept | `knowledge-cards/concepts/explicit-control.md` | complete |
| 一帧现代渲染流程 | 1 | required | mixed | `knowledge-cards/flows/frame-rendering-flow.md` | complete |
| Command 提交流程 | 3 | required | core | `knowledge-cards/flows/command-submit-flow.md` | complete |
| 资源绑定流程 | 6 | required | core | `knowledge-cards/flows/resource-binding-flow.md` | complete |
| Render Pass / Framebuffer | 4 | historical | core historical path | `knowledge-cards/evolution/dynamic-rendering-evolution.md` | complete |
| 旧同步模型 | 7 | historical | core historical path | `knowledge-cards/evolution/synchronization2-evolution.md` | complete |
| Acquire / Render / Present 流程 | 8 | required | VK_KHR_swapchain | `knowledge-cards/flows/presentation-flow.md` | complete |
| Mesh Shader | 9 | extension | VK_EXT_mesh_shader | `knowledge-cards/evolution/extension-roadmap.md` | complete |
| Ray Tracing | 9 | extension | KHR extension family | `knowledge-cards/evolution/extension-roadmap.md` | complete |
| Frame Graph | 14 | required | concept | `knowledge-cards/concepts/frame-graph.md` | complete |
| Bindless | 16 | required | core 1.2+ basis | `knowledge-cards/concepts/bindless.md` | complete |
| Bindless 演进 | 16 | supporting | core 1.2+ / EXT | `knowledge-cards/evolution/bindless-evolution.md` | complete |
| GPU-driven Rendering | 17 | required | concept | `knowledge-cards/concepts/gpu-driven.md` | complete |

## 错误卡覆盖

`type: error` 的卡按错误类别组织，用于 Stage 13 的契约思维教学；引用 VUID 只写类别，不要求记忆编号。

| ID | Stage | Card | Status |
|---|---|---|---|
| err-descriptor-not-bound | 13 | `knowledge-cards/errors/err-descriptor-not-bound.md` | complete |
| err-wrong-queue-family | 13 | `knowledge-cards/errors/err-wrong-queue-family.md` | complete |
| err-image-layout-mismatch | 13 | `knowledge-cards/errors/err-image-layout-mismatch.md` | complete |
| err-missing-sync | 13 | `knowledge-cards/errors/err-missing-sync.md` | complete |
| err-premature-destroy | 13 | `knowledge-cards/errors/err-premature-destroy.md` | complete |
| err-shader-input-mismatch | 13 | `knowledge-cards/errors/err-shader-input-mismatch.md` | complete |
