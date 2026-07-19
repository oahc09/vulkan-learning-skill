---
id: layer-extension
type: object
stage: stage-02-device-model
coverage: supporting
api_status: mixed
---
# Layer / Extension / Debug
- 一句话：Layer 注入工具行为，Extension 增加能力，Debug Messenger 接收诊断信息。
- 为什么存在：核心 API 之外需要可发现的功能和开发期观察面。
- 一帧位置：初始化与开发支持，不在 GPU 执行链本体。
- 负责：能力协商/诊断；不负责：替代 Device、Queue 或同步正确性。
- 关系：实例或设备范围启用；Debug 通常由 `VK_EXT_debug_utils` 提供。
- 心智模型：扩展不是“新版 Core”的同义词。
- Vulkan 1.4：状态逐项核验；Debug Messenger 非 Core。
- 检查：为何常用扩展仍不能称为 Core？
