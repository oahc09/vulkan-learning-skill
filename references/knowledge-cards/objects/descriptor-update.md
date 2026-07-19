---
id: descriptor-update
type: object
stage: stage-06-descriptor-model
coverage: required
api_status: core-concept
---
# Descriptor Write / Update
- 一句话：把具体 Buffer、ImageView、Sampler 等写入 DescriptorSet 的绑定槽位。
- 为什么存在：Layout 只定义接口，运行时还需填入实际资源。
- 一帧位置：Set 分配后、被命令绑定和 shader 使用前。
- 负责：更新映射内容；不负责：复制底层资源或改变 Layout。
- 关系：目标是 DescriptorSet；来源是资源及其视图。
- 心智模型：填写地址簿，不是搬运资源数据。
- Vulkan 1.4：Core；更新时序须遵守使用中规则。
- 检查：Update 是否把整张 Image 复制进 Set？
