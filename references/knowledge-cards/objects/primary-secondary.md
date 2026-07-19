---
id: primary-secondary
type: object
stage: stage-03-command-model
coverage: required
api_status: core-concept
---
# Primary / Secondary Command Buffer
- 一句话：Primary 形成可提交顶层序列，Secondary 是由 Primary 执行的可组合命令片段。
- 为什么存在：支持层级组织和并行录制。
- 一帧位置：命令记录阶段。
- 负责：表达命令层级；不负责：创建线程或自动并行执行。
- 关系：都来自 CommandPool；Queue 直接提交 Primary。
- 心智模型：文档与被引用章节，而非主/子 GPU 线程。
- Vulkan 1.4：Core。
- 检查：Secondary 为什么不能替代 Queue 提交入口？
