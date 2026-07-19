---
id: vk-descriptor-set
type: object
stage: stage-06-descriptor-model
coverage: required
api_status: core
---
# VkDescriptorSet
- 一句话：按既定 Layout 携带当前 shader 资源绑定内容的集合。
- 为什么存在：让同一 Pipeline 接口在 Draw 间连接不同具体资源。
- 一帧位置：CommandBuffer 绑定资源后、Shader 访问前。
- 负责：保存 descriptor 绑定内容；不负责：拥有资源数据或定义 Pipeline 接口全集。
- 关系：从 Pool 分配，遵循 SetLayout，绑定时匹配 PipelineLayout。
- 心智模型：已填好的接口表，不是资源本身。
- Vulkan 1.4：Core。
- 检查：更换 DescriptorSet 会必然更换 Pipeline 吗？
