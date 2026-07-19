---
id: descriptor-indexing
type: object
stage: stage-06-descriptor-model
coverage: supporting
api_status: core-1.2+
---
# Descriptor Indexing
- 一句话：扩展 descriptor 数组的动态索引与绑定灵活性。
- 为什么存在：支持更大、更不规则的资源集合访问模型。
- 一帧位置：传统 DescriptorSet 基础之上的现代资源组织。
- 负责：提供特性与绑定行为；不负责：废除 Layout/Set 基础模型。
- 关系：与 DescriptorSetLayout、Shader 索引和特性启用关联。
- 心智模型：更灵活的索引规则，不是 Descriptor Buffer。
- Vulkan 1.4：Vulkan 1.2 起 Core，具体 feature 仍需查询启用。
- 检查：Core 能力是否等于无需检查 feature？
