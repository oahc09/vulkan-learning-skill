---
id: acquire-present
type: object
stage: stage-08-presentation
coverage: required
api_status: VK_KHR_swapchain
---
# Acquire / Present Info
- 一句话：Acquire 取得可用图像索引，Present 把完成的图像交还呈现队列。
- 为什么存在：图像由应用与呈现引擎轮流使用，必须明确交接。
- 一帧位置：一帧渲染的前门与后门。
- 负责：图像可用/交付协议；不负责：自动记录渲染命令或保证资源依赖。
- 关系：Acquire signal 同步对象；提交等待它并 signal render-finished；Present 等待完成信号。
- 心智模型：借出与归还，不是显示函数的一步直达。
- Vulkan 1.4：`VK_KHR_swapchain`。
- 检查：为何 Present 必须等待渲染完成？
