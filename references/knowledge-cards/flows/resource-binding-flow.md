---
id: resource-binding-flow
type: flow
stage: stage-06-descriptor-model
---
# 资源绑定流程
## 目标
让 Shader 的资源声明在运行时连接到具体 Buffer、Image 与 Sampler。
## 步骤
`Shader 接口 → DescriptorSetLayout → PipelineLayout → Pool 分配 Set → Update → Bind → Shader 访问`
## 涉及对象
PipelineLayout、DescriptorSetLayout、DescriptorPool、DescriptorSet、资源视图。
## 关键理解
Layout 描述接口兼容性，Set 携带当前绑定内容。
## 相关 Stage
Stage 4、5、6。
