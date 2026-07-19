---
id: timeline-semaphore
type: object
stage: stage-07-synchronization
coverage: required
api_status: core-1.2+
---
# Timeline Semaphore
- 一句话：用单调递增计数值表达多次 GPU 进度的 Semaphore。
- 为什么存在：比一次性二元信号更自然地表示长期工作时间线。
- 一帧位置：多提交或多帧依赖衔接。
- 负责：按值 wait/signal，且支持 Host 交互；不负责：替代资源 barrier 的访问范围。
- 关系：提交信息携带等待/信号值。
- 心智模型：带里程碑的进度尺，不是自动同步所有资源。
- Vulkan 1.4：Vulkan 1.2 起 Core。
- 检查：值达到 5 能说明哪些工作完成？
