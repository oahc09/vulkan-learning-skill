---
id: frame-rendering-flow
type: flow
stage: stage-01-rendering-flow
---
# 一帧现代渲染流程
## 起点与终点
从应用数据到可呈现的 Swapchain Image。
## 主流程图
`准备资源 → 记录命令 → Begin Dynamic Rendering → 绑定 Pipeline/资源 → Draw → Queue 提交 → 同步 → Present`
## 每一步输入与输出
数据成为资源；意图成为命令；Pipeline 处理 Draw；同步建立先后与可见性；Present 交给窗口系统。
## 涉及对象
Buffer、Image、CommandBuffer、Pipeline、Queue、Semaphore、Swapchain。
## 关键同步点
Acquire 后再写图像；渲染完成后再 Present。
## 常见错误顺序
把录制当执行，或把 Draw 当显示完成。
## 用户应记住什么
一帧是准备、描述、执行、衔接、呈现的链，不是一条 Draw 调用。
