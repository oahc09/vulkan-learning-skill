---
id: vk-submit-info2
type: object
stage: stage-03-command-model
coverage: required
api_status: core-1.3+
---
# VkSubmitInfo2
- 一句话：把 CommandBuffer、等待与信号按现代 Synchronization2 模型组成一次 Queue 提交。
- 为什么存在：明确表达提交内每个工作与同步项。
- 一帧位置：录制结束与 Queue 执行之间。
- 负责：描述提交批次；不负责：存储命令或代替同步对象。
- 关系：交给 vkQueueSubmit2；引用 CommandBuffer/Semaphore 信息。
- 心智模型：提交清单，不是命令容器。
- Vulkan 1.4：Core（1.3 晋升）；旧 VkSubmitInfo 仅作背景。
- 检查：SubmitInfo2 与 CommandBuffer 各描述什么？
