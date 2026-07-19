---
id: vk-physical-device
type: object
stage: stage-02-device-model
coverage: required
api_status: core
---
# VkPhysicalDevice
- 一句话：实现暴露给应用的某个物理设备能力句柄。
- 为什么存在：机器可能有多个、能力不同的实现可选。
- 一帧位置：发现与能力选择阶段。
- 负责：被枚举、提供 properties/features/queue families；不负责：由应用创建或直接承载命令。
- 关系：Instance 枚举它；它是创建 Device 的依据。
- 心智模型：可查询的候选硬件，不等于逻辑使用环境。
- Vulkan 1.4：Core。
- 检查：为何 PhysicalDevice 不由应用创建？
