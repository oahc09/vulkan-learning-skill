---
id: vk-device-memory
type: object
stage: stage-05-resource-model
coverage: required
api_status: core
---
# VkDeviceMemory
- 一句话：从设备内存类型分配出的原始内存对象。
- 为什么存在：资源描述与实际存储位置/性质是不同决策。
- 一帧位置：资源创建后绑定、GPU 访问前。
- 负责：提供存储；不负责：解释数据是顶点、纹理或附件。
- 关系：满足 Memory Requirements 后绑定 Buffer/Image。
- 心智模型：地块，不是建在上面的资源结构。
- Vulkan 1.4：Core。
- 检查：创建 Image 为什么不等于已经拥有其内存？
