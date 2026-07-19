---
id: queue-family
type: object
stage: stage-02-device-model
coverage: required
api_status: core-concept
---
# Queue Family
- 一句话：物理设备按支持的工作类型组织的队列能力族。
- 为什么存在：不同队列可能支持 graphics、compute、transfer 或 present 等能力。
- 一帧位置：设备选择与队列规划。
- 负责：描述队列来源与能力；不负责：接收提交（那是 VkQueue）。
- 关系：从 PhysicalDevice 查询；创建 Device 时请求其中的队列。
- 心智模型：队列“岗位类别”，不是队列实例。
- Vulkan 1.4：Core 概念；Present 支持涉及 Surface KHR。
- 检查：Queue Family 与 Queue 为何不是同一个对象？
