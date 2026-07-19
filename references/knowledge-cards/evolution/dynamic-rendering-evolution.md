---
id: dynamic-rendering-evolution
type: evolution
stage: stage-09-vulkan14-modern
api_status: core
---
# Render Pass Model → Dynamic Rendering
## 旧模型解决什么问题
RenderPass/Subpass/Framebuffer 预先组织附件和渲染关系。
## 为什么现代架构需要变化
许多渲染器需要更直接、局部地声明当前附件。
## Vulkan 1.4 主线
Dynamic Rendering 已是 Core，以 begin/end rendering 与附件信息描述当前渲染实例。
## 仍需知道的兼容关系
传统模型仍有效；本课只把它放在历史背景。
## 不应得出的错误结论
Dynamic Rendering 不会替应用创建 Pipeline、附件或同步。
