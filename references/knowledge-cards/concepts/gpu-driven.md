---
id: gpu-driven
type: concept
stage: stage-17-gpu-driven
---
# GPU-driven Rendering
## 要解决的问题
百万级物体场景中，"剔除 + 生成 Draw 清单"由 CPU 串行完成：判断天然并行却跑在串行核心上，清单本身也是 CPU 负担。
## 传统做法
CPU 逐物体剔除、逐个登记 Draw 命令，再提交给 Queue。
## GPU-driven 的选择
决定权与数据都留在 GPU：Compute pass 做剔除与 LOD 选择，把结果写入 indirect draw 参数缓冲；图形队列一次 Draw Indirect 执行整批。
## 得到什么
剔除与 Draw 生成大规模并行化，CPU 每帧工作量与场景规模解耦。
## 付出什么
compute → graphics 需要显式依赖（Barrier/Semaphore）；参数与资源依赖 Bindless；GPU 生成的内容 CPU 不可预览。
## 相关机制
是 Frame Graph、Bindless、Synchronization2 的集成点。Mesh Shader（VK_EXT_mesh_shader）是并行生成几何的另一入口，属于扩展方向，不是 Vulkan 1.4 Core。
## 一句话心智模型
CPU 从"逐个指挥"退到"下达总指令"，画什么的决定由 GPU 现场做出。
