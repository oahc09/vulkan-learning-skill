---
id: quiz-stage-00-why-vulkan
stage: stage-00-why-vulkan
level: 0
---
## R1（回忆）
Question: Vulkan 相比隐式 API，把哪些决定从驱动交还给了应用？
Expected: 资源布局、状态切换、同步时机等由应用显式描述，驱动不再运行时猜测。
If-wrong: 复习 [Explicit Control](../knowledge-cards/concepts/explicit-control.md)。

## R2（理解）
Question: 显式控制换来了什么，又付出了什么？
Expected: 得到可预测的低开销与并行空间，付出更高的应用复杂度与更多责任。
If-wrong: 复习 Explicit Control 卡的“得到什么/付出什么”。

## R3（应用）
Question: 团队宣称“换成 Vulkan 性能一定提升”，这个说法哪里不严谨？
Expected: 性能是显式设计的可能收益而非无条件保证，取决于应用是否利用了显式能力。
If-wrong: 复习 Explicit Control 卡与 Stage 0 的 Reveal。
