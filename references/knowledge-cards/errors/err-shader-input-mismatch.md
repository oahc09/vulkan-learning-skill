---
id: err-shader-input-mismatch
type: error
stage: stage-13-validation-mindset
---
# Shader 接口与 Pipeline 状态不匹配
## 用户以为
Shader 编译通过就能直接用，管线状态随便配。
## 实际契约
Shader 的顶点输入声明、推送常量、描述符接口必须与 Pipeline 的顶点状态、PipelineLayout 一致；不一致即违约。
## 正确心智模型
Shader 与 Pipeline 是一份"接口合同"的两半：一边声明要什么，另一边承诺给什么，两边必须逐项对上。
## 对应 Validation 类别
管线与 Shader 接口一致性检查。
## 相关卡片
- [VkShaderModule](../objects/vk-shader-module.md)
- [VkPipelineLayout](../objects/vk-pipeline-layout.md)
- [Dynamic State](../objects/dynamic-state.md)
