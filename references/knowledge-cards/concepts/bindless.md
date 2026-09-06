---
id: bindless
type: concept
stage: stage-16-bindless
---
# Bindless（索引化资源访问）
## 要解决的问题
每 Draw 前重新绑定 DescriptorSet：Draw 数增长时绑定次数线性增长，CPU 成为瓶颈。
## 传统做法
CPU 为每个 Draw 准备并绑定对应的 DescriptorSet。
## Bindless 的选择
把全场景资源放进巨大的描述符数组（unbounded array），一次绑定；Draw 只携带索引，Shader 内按索引取资源。
## 得到什么
绑定调用大幅减少、命令流状态更稳定，利于多线程录制与渲染图 Pass 划分。
## 付出什么
索引合法性与资源有效性责任转移到应用侧：越界或悬空索引不再被绑定环节拦截。
## Core/Extension
能力基础是 Descriptor Indexing（Vulkan 1.2 起 Core）；Descriptor Buffer（VK_EXT_descriptor_buffer）是另一条扩展路线，不是 Core。
## 一句话心智模型
Bindless 把"逐次接线"换成"一次装好整个配电盘，按编号取电"。
