# Learning Path

严格按下列顺序推进。每次只读取当前 Stage；回顾不改变进度，后续内容只给一句预览。

| 顺序 | Stage | 形成的模型 | 文件 |
|---:|---|---|---|
| 0 | 为什么需要 Vulkan | 显式 GPU API 的设计动机 | [Stage 0](stages/stage-00-why-vulkan.md) |
| 1 | 一帧画面如何产生 | 现代一帧完整主线 | [Stage 1](stages/stage-01-rendering-flow.md) |
| 2 | Vulkan 如何连接 GPU | Instance → PhysicalDevice → Device → Queue | [Stage 2](stages/stage-02-device-model.md) |
| 3 | 如何组织 GPU 工作 | Record → Submit → Execute | [Stage 3](stages/stage-03-command-model.md) |
| 4 | GPU 如何完成绘制 | Pipeline 与 Dynamic Rendering | [Stage 4](stages/stage-04-pipeline.md) |
| 5 | GPU 数据模型 | Memory、Buffer、Image、View、Sampler | [Stage 5](stages/stage-05-resource-model.md) |
| 6 | 资源如何连接 Shader | Layout、Descriptor、Shader 接口 | [Stage 6](stages/stage-06-descriptor-model.md) |
| 7 | GPU 同步模型 | Fence、Semaphore、Barrier 各司其职 | [Stage 7](stages/stage-07-synchronization.md) |
| 8 | 结果如何显示 | Surface、Swapchain、Acquire、Present | [Stage 8](stages/stage-08-presentation.md) |
| 9 | Vulkan 1.4 现代能力 | Core 主线回顾与扩展地图 | [Stage 9](stages/stage-09-vulkan14-modern.md) |

主线降级表达：`发现设备 → 准备资源 → 记录命令 → Dynamic Rendering/Pipeline 绘制 → Queue 提交 → Synchronization2 同步 → Present`。

## 最小状态

```yaml
course: vulkan-1.4-foundation
current_stage: stage-00-why-vulkan
stage_status: active
completed_stages: []
skipped_stages: []
current_question: opening
revealed_questions: []
question_timeout_seconds: 20
concepts_understood: []
weak_points: []
cards_seen: []
```

状态流：`NOT_STARTED → STAGE_ACTIVE → STAGE_REVIEW? → STAGE_CHECKPOINT → STAGE_COMPLETE | STAGE_SKIPPED → NEXT_STAGE → COURSE_COMPLETE`。

`question_timeout_seconds` 只是建议思考时长。Skill 无法在用户沉默时后台唤醒；只有用户发送“不知道”“超时”“跳过本题”时才进入提示或揭示分支。`skipped_stages` 与 `completed_stages` 必须始终分开。
