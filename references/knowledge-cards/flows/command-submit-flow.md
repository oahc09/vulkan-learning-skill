---
id: command-submit-flow
type: flow
stage: stage-03-command-model
---
# 命令提交流程
## 目标
把 CPU 组织好的未来 GPU 工作交给设备异步执行。
## 步骤
`CommandPool 分配 → CommandBuffer 录制/结束 → VkSubmitInfo2 描述提交 → Queue 接收 → GPU 执行`
## 涉及对象
Device、CommandPool、CommandBuffer、Queue、Semaphore/Fence。
## 关键理解
录制发生在 CPU；提交建立队列工作；执行发生在 GPU 时间线上。
## 相关 Stage
Stage 2、3、7。
