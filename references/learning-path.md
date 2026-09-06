# Learning Path

课程分三条路线。每次只读取当前 Stage；回顾不改变进度，后续内容只给一句预览。

## Foundation（Level 0，默认路线）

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

## Level 1：生命周期与正确性

入口：Foundation 全部 Stage 完成（completed 或按规则 skipped 后用户显式要求进入）或用户直接说“学习对象生命周期/进入 Level 1”。未满足前置时只给一句话预览，不进入。

| 顺序 | Stage | 形成的模型 | 文件 |
|---:|---|---|---|
| 10 | 对象的生命周期 | 创建 → 使用 → 销毁的依赖链，"谁能先死" | [Stage 10](stages/stage-10-lifecycle.md) |
| 11 | Pool 与分配回收 | Pool 类对象的分配、重置与回收模型 | [Stage 11](stages/stage-11-pools.md) |
| 12 | Frame in Flight | CPU 领先 GPU 的后果与可安全复用的边界 | [Stage 12](stages/stage-12-frames-in-flight.md) |
| 13 | 验证层思维 | Validation 是显式契约的运行时检查器 | [Stage 13](stages/stage-13-validation-mindset.md) |

Level 1 主线降级表达：`先创建依赖 → 记录期间对象必须存活 → 用 Fence 界定可复用/可销毁 → 让 Validation 替你检查契约`。

## Level 2：现代渲染架构

入口：Level 1 完成。未满足前置时只给一句话预览，不进入。

| 顺序 | Stage | 形成的模型 | 文件 |
|---:|---|---|---|
| 14 | 为什么需要渲染图 | 手写 Barrier 在复杂帧内的组合爆炸 | [Stage 14](stages/stage-14-frame-graph-motivation.md) |
| 15 | 渲染图如何工作 | 资源声明、Pass 依赖、自动 Barrier 与生命周期 | [Stage 15](stages/stage-15-frame-graph-model.md) |
| 16 | Bindless 资源访问 | 从"每 Draw 绑定"到"索引化全局描述符" | [Stage 16](stages/stage-16-bindless.md) |
| 17 | GPU-driven 渲染 | 把"哪些要画"的决定从 CPU 移到 GPU | [Stage 17](stages/stage-17-gpu-driven.md) |

Level 2 主线降级表达：`声明这一帧要做什么 → 图谱推导依赖与 Barrier → 描述符索引化 → GPU 自己决定画什么`。

## 复习模式

独立入口（"开始复习""考考我"），不属于任何路线。题目来自 [quizzes/](quizzes/)，按 teaching-method.md 的选题优先级抽取；复习不改变 `current_stage` 与 `current_level`。

## 最小状态

```yaml
course: vulkan-1.4-foundation
current_stage: stage-00-why-vulkan
current_level: 0
stage_status: active
completed_stages: []
skipped_stages: []
current_question: opening
revealed_questions: []
question_timeout_seconds: 20
concepts_understood: []
weak_points: []
cards_seen: []
review_history: []
```

状态流（Foundation）：`NOT_STARTED → STAGE_ACTIVE → STAGE_REVIEW? → STAGE_CHECKPOINT → STAGE_COMPLETE | STAGE_SKIPPED → NEXT_STAGE → COURSE_COMPLETE → (REVIEW | LEVEL1_ENTRY)`。
Level 路线：`LEVEL1_ENTRY → STAGE_ACTIVE(10..13) → LEVEL1_COMPLETE → LEVEL2_ENTRY → STAGE_ACTIVE(14..17) → LEVEL2_COMPLETE`。

`question_timeout_seconds` 只是建议思考时长。Skill 无法在用户沉默时后台唤醒；只有用户发送“不知道”“超时”“跳过本题”时才进入提示或揭示分支。`skipped_stages` 与 `completed_stages` 必须始终分开。`review_history` 只追加，不用于改变路线进度。
