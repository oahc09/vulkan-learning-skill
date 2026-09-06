---
id: bindless-evolution
type: evolution
stage: stage-16-bindless
api_status: mixed
---
# 传统描述符绑定 → Bindless
## 旧模型解决什么问题
每个 Draw 的资源需求各不相同，逐次绑定 DescriptorSet 精确且简单。
## 为什么现代架构需要变化
物体规模上到数千上万后，逐次绑定的 CPU 开销与命令流状态抖动成为瓶颈；多线程录制也需要更稳定的状态。
## 现代路径
以 Descriptor Indexing（Core 1.2+）为基础：大容量描述符数组一次绑定，Shader 内按索引访问，即 Bindless 模式。
## 仍需知道的兼容关系
传统逐 Draw 绑定依然完全合法，初学者先理解它再理解 Bindless；Descriptor Buffer（VK_EXT_descriptor_buffer）用显式地址表替代描述符对象，是扩展路线。
## 不应得出的错误结论
- Bindless 不是 Vulkan 1.4 新增的单一 API，而是基于 Core 能力的使用模式。
- 不能把 Descriptor Buffer 说成 Core；能力边界以规范标注为准。
