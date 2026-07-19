---
id: descriptor-buffer
type: object
stage: stage-06-descriptor-model
coverage: extension
api_status: VK_EXT_descriptor_buffer
---
# Descriptor Buffer
- 一句话：将 descriptor 数据放入可绑定 Buffer 的扩展资源模型。
- 为什么存在：让应用以更直接的数据布局方式管理大量 descriptor。
- 一帧位置：Stage 9 的现代扩展预览。
- 负责：扩展式 descriptor 存储/绑定；不负责：成为 Vulkan 1.4 Core 默认路径。
- 关系：与 Buffer、布局信息和 shader 资源访问关联。
- 心智模型：另一种 descriptor 承载方式，不应跳过基础接口理解。
- Vulkan 1.4：`VK_EXT_descriptor_buffer`，非 Core。
- 检查：为何本课先学 DescriptorSet？
