---
id: vk-semaphore
type: object
stage: stage-07-synchronization
coverage: required
api_status: core
---
# VkSemaphore
- 一句话：在 Queue 操作之间表达 GPU 侧等待与信号的同步对象。
- 为什么存在：异步提交和 Present 需要在不阻塞 Host 的情况下衔接。
- 一帧位置：Acquire、submit 与 Present 之间。
- 负责：跨 Queue 操作的执行顺序；不负责：单独定义完整内存可见范围或供 Host 以 binary 模式等待。
- 关系：被提交/Present 等待或 signal；timeline 形式带值。
- 心智模型：GPU 时间线之间的接力棒。
- Vulkan 1.4：Core。
- 检查：Semaphore 与 Fence 的观察者分别是谁？
