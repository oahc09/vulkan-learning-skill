---
id: quiz-stage-02-device-model
stage: stage-02-device-model
level: 0
---
## R1（回忆）
Question: Instance、PhysicalDevice、Device、Queue 四者的角色各是什么？
Expected: Instance 是发现入口；PhysicalDevice 是被枚举的硬件候选；Device 是启用能力后的逻辑环境；Queue 是提交入口。
If-wrong: 复习 [VkInstance](../knowledge-cards/objects/vk-instance.md) 与 [VkDevice](../knowledge-cards/objects/vk-device.md)。

## R2（理解）
Question: Features 查询返回“支持”，为什么还不等于“能用”？
Expected: 必须在创建 Device 时显式启用，启用后才可使用；支持是事实，启用是决定。
If-wrong: 复习 [Features / Properties](../knowledge-cards/objects/features-properties.md)。

## R3（应用）
Question: 应用想提交计算任务，应该怎样找到正确的 Queue？
Expected: 查询 Queue Family 找到支持 compute 的家族，再从 Device 的该家族获取 VkQueue。
If-wrong: 复习 [Queue Family](../knowledge-cards/objects/queue-family.md)。
