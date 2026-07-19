---
id: synchronization2-evolution
type: evolution
stage: stage-09-vulkan14-modern
api_status: core
---
# 旧同步表达 → Synchronization2
## 背景
旧提交和 barrier 将阶段、访问与依赖分散在不同形态中。
## 现代模型
VkSubmitInfo2、VkDependencyInfo 与 *2 stage/access masks 统一表达依赖。
## 变化原因
让每个等待、信号和 barrier 的范围更明确、可组合。
## 相关对象
Queue、Semaphore、Barrier、DependencyInfo。
## Core/Extension 状态
Synchronization2 自 Vulkan 1.3 起为 Core，属于 Vulkan 1.4 Core。
