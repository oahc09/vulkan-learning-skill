---
id: vk-queue
type: object
stage: stage-02-device-model
coverage: required
api_status: core
---
# VkQueue
- 一句话：逻辑设备提供的 GPU 工作提交入口。
- 为什么存在：异步设备需要有序接收提交批次。
- 一帧位置：CommandBuffer 之后、GPU 执行之前，也可承担 Present。
- 负责：接收 submit/present；不负责：录制命令或定义 Pipeline。
- 关系：来自 Device 的某个 Queue Family；消费 CommandBuffer 和同步信息。
- 心智模型：工作入口/时间线，不是 GPU 线程。
- Vulkan 1.4：Core；Present 操作来自 KHR swapchain。
- 检查：为何 CommandBuffer 不能自己开始执行？
