---
id: quiz-stage-01-rendering-flow
stage: stage-01-rendering-flow
level: 0
---
## R1（回忆）
Question: 按数据准备、任务描述、GPU 执行、图像呈现四层，说出对应环节。
Expected: 准备 Buffer/Image → 记录 CommandBuffer → Queue 提交执行 Pipeline 绘制 → Swapchain Present。
If-wrong: 复习 [一帧渲染流程](../knowledge-cards/flows/frame-rendering-flow.md)。

## R2（理解）
Question: 为什么“记录命令”和“GPU 执行”是分开的两个阶段？
Expected: CPU 先把未来工作录进 CommandBuffer，再一次性提交给异步执行的 GPU，两者解耦以避免 CPU 拖累 GPU。
If-wrong: 复习一帧流程卡的“常见错误顺序”。

## R3（应用）
Question: 一帧里最后画出的像素来自哪张图像？它是谁创建的？
Expected: 来自 Swapchain 提供的可呈现 Image，由 Swapchain/呈现系统管理，不是应用凭空创建。
If-wrong: 复习 frame-rendering-flow 卡与 swapchain-image 卡。
