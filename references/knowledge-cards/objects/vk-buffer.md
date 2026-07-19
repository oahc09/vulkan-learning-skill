---
id: vk-buffer
type: object
stage: stage-05-resource-model
coverage: required
api_status: core
---
# VkBuffer
- 一句话：线性字节范围的 GPU 资源对象。
- 为什么存在：统一表达顶点、索引、uniform、storage、传输等线性数据用途。
- 一帧位置：资源准备与 shader/命令访问。
- 负责：大小、用途与访问身份；不负责：自身就是内存或定义元素格式的所有情形。
- 关系：绑定 DeviceMemory；可被 Descriptor 或命令引用。
- 心智模型：有用途的线性资源视图，不是字节分配本身。
- Vulkan 1.4：Core。
- 检查：Buffer 与 DeviceMemory 各自解决什么？
