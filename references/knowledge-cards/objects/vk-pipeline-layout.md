---
id: vk-pipeline-layout
type: object
stage: stage-04-pipeline
coverage: required
api_status: core
---
# VkPipelineLayout
- 一句话：定义 Pipeline 可见的 descriptor set layouts 与 push constants 接口。
- 为什么存在：让 shader 资源接口与命令绑定保持兼容合同。
- 一帧位置：Pipeline 创建与资源绑定交界。
- 负责：接口布局；不负责：持有具体 Buffer/Image 或 shader 算法。
- 关系：组合 DescriptorSetLayout；被 Pipeline 与绑定命令引用。
- 心智模型：插座规格，不是插入的资源。
- Vulkan 1.4：Core。
- 检查：PipelineLayout 与 DescriptorSet 的差异是什么？
