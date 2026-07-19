---
id: features-properties
type: object
stage: stage-02-device-model
coverage: required
api_status: core
---
# Features2 / Properties2
- 一句话：分别回答“能否启用能力”和“设备具有何种固定特征/限制”。
- 为什么存在：应用必须先检查再选择和启用，而不能假设支持。
- 一帧位置：设备选择与 Device 创建之前。
- 负责：查询能力布尔项、限制与属性；不负责：自动启用或创建对象。
- 关系：查询 PhysicalDevice；Features 进入 Device 能力合同。
- 心智模型：Properties 是事实，Features 是可选择启用的能力。
- Vulkan 1.4：`vkGetPhysicalDevice*2` 为 Core。
- 检查：支持某 feature 是否等于已经启用？
