---
id: err-descriptor-not-bound
type: error
stage: stage-13-validation-mindset
---
# 描述符未绑定就绘制
## 用户以为
资源创建好了，Shader 就能用到。
## 实际契约
Pipeline 的 DescriptorSetLayout 声明的每个绑定，在绘制前必须绑定按该 Layout 填好的 DescriptorSet。
## 正确心智模型
描述符是 Shader 与资源之间的"接线"：创建资源只是装了插座，绑定时才真正接线。
## 对应 Validation 类别
绘制时的绑定完整性检查（描述符集合/管线兼容性类别）。
## 相关卡片
- [VkDescriptorSet](../objects/vk-descriptor-set.md)
- [Descriptor 更新](../objects/descriptor-update.md)
- [资源绑定流程](../flows/resource-binding-flow.md)
