---
id: vk-descriptor-set-layout
type: object
stage: stage-06-descriptor-model
coverage: required
api_status: core
---
# VkDescriptorSetLayout
- 一句话：描述一个 descriptor set 各 binding 的类型、数量和 shader 可见性。
- 为什么存在：在具体资源绑定前建立稳定接口合同。
- 一帧位置：PipelineLayout 与 DescriptorSet 之间。
- 负责：接口结构；不负责：持有当前 Buffer/Image。
- 关系：进入 PipelineLayout；用于分配兼容 DescriptorSet。
- 心智模型：插座排布，不是插头里的资源。
- Vulkan 1.4：Core。
- 检查：Layout 相同是否意味着绑定内容相同？
