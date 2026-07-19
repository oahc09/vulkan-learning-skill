---
id: vk-buffer-view
type: object
stage: stage-05-resource-model
coverage: required
api_status: core
---
# VkBufferView
- 一句话：以指定格式解释 Buffer 某个范围的视图。
- 为什么存在：texel buffer 访问需要格式化解释。
- 一帧位置：Buffer 与特定 shader descriptor 访问之间。
- 负责：范围与格式解释；不负责：复制数据、拥有内存或适用于所有 Buffer 用途。
- 关系：引用 Buffer；可进入 uniform/storage texel buffer descriptor。
- 心智模型：观察窗口，不是另一个 Buffer。
- Vulkan 1.4：Core。
- 检查：创建 BufferView 会复制 Buffer 内容吗？
