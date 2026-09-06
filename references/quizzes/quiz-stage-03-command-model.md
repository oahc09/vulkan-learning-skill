---
id: quiz-stage-03-command-model
stage: stage-03-command-model
level: 0
---
## R1（回忆）
Question: CommandPool、CommandBuffer、Queue 三者谁分配谁、谁消费谁？
Expected: Pool 分配 CommandBuffer；应用向 CommandBuffer 记录命令；Queue 消费提交的 CommandBuffer。
If-wrong: 复习 [VkCommandBuffer](../knowledge-cards/objects/vk-command-buffer.md)。

## R2（理解）
Question: 记录命令时 GPU 在执行这些命令吗？
Expected: 不是。记录只是 CPU 侧写入命令容器，提交后 GPU 才执行。
If-wrong: 复习 [命令提交流程](../knowledge-cards/flows/command-submit-flow.md)。

## R3（应用）
Question: 提交时用什么结构承载命令批次？
Expected: 现代 SubmitInfo2（Vulkan 1.3 Core），旧 VkSubmitInfo 只是历史兼容背景。
If-wrong: 复习 [VkSubmitInfo2](../knowledge-cards/objects/vk-submit-info2.md)。
