---
id: dynamic-state
type: object
stage: stage-04-pipeline
coverage: required
api_status: core-concept
---
# Dynamic State
- 一句话：允许部分流水线状态在录制命令时设置，而非固化在 Pipeline 中。
- 为什么存在：避免仅因少量可变状态创建过多 Pipeline。
- 一帧位置：绑定 Pipeline 后、Draw 前的命令状态。
- 负责：被声明为 dynamic 的状态值；不负责：让所有 Pipeline 状态自动可变。
- 关系：Pipeline 声明动态项；CommandBuffer 设置值。
- 心智模型：受控的可变旋钮，不是“无状态 Pipeline”。
- Vulkan 1.4：Core，具体动态项按版本/扩展核验。
- 检查：为什么 Dynamic State 仍需要 Pipeline？
