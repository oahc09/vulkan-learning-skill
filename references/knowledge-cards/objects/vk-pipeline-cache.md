---
id: vk-pipeline-cache
type: object
stage: stage-04-pipeline
coverage: required
api_status: core
---
# VkPipelineCache
- 一句话：允许实现复用 Pipeline 创建相关数据的缓存对象。
- 为什么存在：Pipeline 编译/构建可能昂贵，复用可减少重复工作。
- 一帧位置：Pipeline 准备期，非渲染执行链。
- 负责：向实现提供缓存机会；不负责：保证命中、替代 Pipeline 或改变结果。
- 关系：Device 创建；Pipeline 创建可使用。
- 心智模型：创建加速提示，不是已创建 Pipeline 集合的抽象。
- Vulkan 1.4：Core。
- 检查：没有 PipelineCache 是否就不能绘制？
