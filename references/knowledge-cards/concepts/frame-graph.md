---
id: frame-graph
type: concept
stage: stage-15-frame-graph-model
---
# Frame Graph（渲染图）
## 要解决的问题
一帧内十几个渲染步骤的两两依赖手工标注组合爆炸：Barrier 数量平方级增长，改一步全线重标；标注过松拖性能、过紧错渲染。
## 传统做法
人工维护每对 Pass 之间的 Barrier、layout 转换与资源生命周期。
## 渲染图的选择
应用只声明每个 Pass 的读写集合，图以 Pass 为节点、资源依赖为边构建 DAG，自动推导同步与生命周期。
## 得到什么
- 自动放置 Barrier 与 layout 转换
- 生命周期不重叠的临时资源显存别名复用
- 按拓扑序决定资源创建与回收时机
## 付出什么
帧结构必须先声明；声明不准确，推导就错——正确性责任仍在应用。
## 相关对象
Pipeline Barrier、VkDependencyInfo、VkRenderingInfo；最终落地为 Dynamic Rendering 与 Synchronization2 调用。
## 一句话心智模型
渲染图是"声明这一帧要做什么，让图推导怎么安全执行"的规划层，不是 Vulkan API。
