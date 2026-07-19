---
id: extension-roadmap
type: evolution
stage: stage-09-vulkan14-modern
api_status: extension
---
# 现代扩展路线
## 背景
基础一帧模型之上仍有面向大规模资源和新几何/光照工作负载的能力。
## 现代模型
Descriptor Buffer、Mesh Shader、Ray Tracing 与 GPU-driven rendering。
## 变化原因
减少绑定开销、改变几何供给或加入光线遍历。
## 相关对象
Buffer、Descriptor、Shader、Pipeline、间接命令。
## Core/Extension 状态
Descriptor Buffer 是 `VK_EXT_descriptor_buffer`；Mesh Shader 是 `VK_EXT_mesh_shader`；Ray Tracing 是 KHR 扩展族。它们不是 Vulkan 1.4 Core。
