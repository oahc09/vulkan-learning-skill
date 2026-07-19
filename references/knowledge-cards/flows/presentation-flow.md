---
id: presentation-flow
type: flow
stage: stage-08-presentation
---
# Acquire / Render / Present
## 目标
安全轮换窗口系统可呈现图像。
## 步骤
`Acquire image → 等待可用 → 渲染 → signal 完成 → Queue Present`
## 涉及对象
Surface、Swapchain、Swapchain Image、Queue、Semaphore。
## 关键理解
应用不拥有屏幕扫描时序；同步把应用渲染与呈现引擎衔接起来。
## 相关 Stage
Stage 7、8。
