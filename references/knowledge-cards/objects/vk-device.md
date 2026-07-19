---
id: vk-device
type: object
stage: stage-02-device-model
coverage: required
api_status: core
---
# VkDevice
- 一句话：应用基于所选 GPU 和已启用能力建立的逻辑设备环境。
- 为什么存在：把硬件候选变成可创建资源、命令与队列的应用上下文。
- 一帧位置：贯穿资源准备到执行。
- 负责：设备级对象与队列的父环境；不负责：等同物理显卡或窗口。
- 关系：由 PhysicalDevice 创建；产生 Queue、Buffer、Pipeline 等。
- 心智模型：应用与一个实现签订的“能力合同”。
- Vulkan 1.4：Core。
- 检查：Device 与 PhysicalDevice 的差异是什么？
