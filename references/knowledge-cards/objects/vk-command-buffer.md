---
id: vk-command-buffer
type: object
stage: stage-03-command-model
coverage: required
api_status: core
---
# VkCommandBuffer
- 一句话：CPU 提前记录 GPU 工作的命令容器。
- 为什么存在：分离工作描述与异步执行，并支持复用/并行准备。
- 一帧位置：资源准备之后、Queue 提交之前。
- 负责：记录 Draw、barrier、rendering 等命令；不负责：自行调度或立即执行。
- 关系：来自 CommandPool；提交给兼容 Queue。
- 心智模型：未来工作清单，不是 GPU 线程。
- Vulkan 1.4：Core。
- 检查：录制完成时 GPU 是否已经画完？
