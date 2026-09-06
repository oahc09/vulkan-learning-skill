---
id: quiz-stage-06-descriptor-model
stage: stage-06-descriptor-model
level: 0
---
## R1（回忆）
Question: DescriptorSetLayout、DescriptorPool、DescriptorSet 的分工是什么？
Expected: Layout 声明绑定结构（合同模板）；Pool 分配 Set 的内存；Set 是按 Layout 填好的实际绑定集合。
If-wrong: 复习 [VkDescriptorSet](../knowledge-cards/objects/vk-descriptor-set.md)。

## R2（理解）
Question: Shader 怎么“知道”用哪个 Buffer？
Expected: Shader 只声明槽位（set/binding），运行时通过绑定的 DescriptorSet 把槽位接到具体资源视图。
If-wrong: 复习 [资源绑定流程](../knowledge-cards/flows/resource-binding-flow.md)。

## R3（应用）
Question: Descriptor Indexing 属于 Vulkan 1.4 Core 吗？
Expected: 是 Core（1.2 起），允许非绑定式更新与更灵活的描述符数组；而 Descriptor Buffer 是 VK_EXT 扩展，不是 Core。
If-wrong: 复习 [Descriptor Indexing](../knowledge-cards/objects/descriptor-indexing.md) 与 [Descriptor Buffer](../knowledge-cards/objects/descriptor-buffer.md)。
