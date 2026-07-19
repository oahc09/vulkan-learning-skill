---
id: explicit-control
type: concept
stage: stage-00-why-vulkan
---
# Explicit Control
## 要解决的问题
驱动若在每次绘制时猜测资源、状态与同步，会产生不可预测的 CPU 开销。
## 传统隐式做法
应用给高层意图，驱动在运行时补齐大量决策。
## Vulkan 的选择
应用预先描述资源、命令、流水线与依赖。
## 得到什么
更可预测的开销、并行准备和跨厂商一致模型。
## 付出什么
更多对象、生命周期与正确性责任。
## 相关对象
Device、Queue、CommandBuffer、Pipeline、资源与同步对象。
## 一句话心智模型
Vulkan 把“替应用猜”变成“由应用明确计划”。
