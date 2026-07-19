---
id: vk-instance
type: object
stage: stage-02-device-model
coverage: required
api_status: core
---
# VkInstance
- 一句话：应用进入 Vulkan 生态的顶层连接点。
- 为什么存在：建立应用级 Vulkan 环境，以枚举物理设备并启用实例层能力。
- 一帧位置：渲染前的“发现设备”。
- 负责：实例扩展/层范围、物理设备发现；不负责：代表 GPU 或执行命令。
- 关系：应用 → Instance → PhysicalDevice；Device 从选定 PhysicalDevice 创建。
- 心智模型：它是发现入口，不是“全局 GPU”。
- Vulkan 1.4：Core 对象；平台 Surface 能力来自 KHR 扩展。
- 检查：为什么没有 Instance 就不能先选择 Device？
