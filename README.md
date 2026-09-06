# Vulkan 1.4 Learning Skill

> A beginner-friendly Codex Skill for building a modern Vulkan 1.4 mental model through a guided, Socratic learning journey.

这是一个面向 Vulkan 初学者的 AI 学习导师 Skill。它不会从 API 参数或三角形代码开始，而是沿着“一帧画面如何产生”的主线，帮助学习者理解 Vulkan 为什么存在、核心对象如何协作，以及现代 Vulkan 1.4 如何组织资源、命令、流水线、同步与呈现。

![Vulkan 1.4 一帧渲染流程](assets/diagrams/frame-rendering-flow.png)

## 适合谁

- 想系统学习 Vulkan，但还没有整体认知的开发者
- 被众多 `Vk*` 对象和同步概念绕晕的初学者
- 希望先理解架构，再进入代码实践的人
- 想了解 Dynamic Rendering、Synchronization2 和 Timeline Semaphore 现代主线的人

它不是 API 查询助手、代码生成器、Debug 手册或性能优化指南。

## 学习路线

课程默认按 Stage 0 → Stage 9 线性推进：

| Stage | 主题 | 核心认知 |
|---:|---|---|
| 0 | 为什么需要 Vulkan | 显式控制与驱动开销 |
| 1 | 一帧画面如何产生 | 资源、命令、执行与呈现主线 |
| 2 | Vulkan 如何连接 GPU | Instance、PhysicalDevice、Device 与 Queue |
| 3 | 如何组织 GPU 工作 | Record → Submit → Execute |
| 4 | GPU 如何完成绘制 | Graphics Pipeline 与 Dynamic Rendering |
| 5 | GPU 数据模型 | Memory、Buffer、Image、View 与 Sampler |
| 6 | 资源如何连接 Shader | Descriptor 与 Pipeline Layout |
| 7 | GPU 同步模型 | Fence、Semaphore、Barrier 与 Synchronization2 |
| 8 | 结果如何显示 | Surface、Swapchain、Acquire 与 Present |
| 9 | Vulkan 1.4 现代能力 | Core 主线回顾与扩展方向 |

## 教学特点

- **苏格拉底式引导**：每轮只问一个主要问题，不一次灌输整章内容。
- **初学者友好**：先给生活化场景，再逐步连接 Vulkan 术语。
- **递进提示**：每题提供两级提示和简明揭示，避免学习卡住。
- **软超时**：每题建议思考约 20 秒；输入“超时”即可获得提示。
- **灵活推进**：支持“跳过本题”和“跳过本阶段”，跳过状态不会被误记为掌握。
- **暂停恢复**：对话内记录当前 Stage、薄弱点和已展示卡片。
- **现代 Vulkan 主线**：以 Dynamic Rendering、Synchronization2 和 Timeline Semaphore 为教学基准。

## 安装

推荐使用 skills CLI 一键安装，它会自动检测宿主（Codex、Claude Code、Cursor 等 30+ 工具）并安装到对应目录：

```bash
npx skills add oahc09/vulkan-learning-skill
```

也可以手动克隆到 Codex Skills 目录：

```bash
git clone https://github.com/oahc09/vulkan-learning-skill.git \
  ~/.codex/skills/vulkan-learning-skill
```

重新启动 Codex 或开启新会话，让 Skill 被重新发现。

手动克隆方式也可以将仓库克隆到任意目录，再把整个目录复制或链接到 `~/.codex/skills/vulkan-learning-skill`。

## 使用

显式调用 Skill：

```text
$vulkan-learning-skill 开始学习 Vulkan 1.4
```

`$vulkan-learning-skill` 是 Codex 的调用语法。在其他宿主（如 ZCode、Claude）中，Skill 名称不变，请按该宿主的 Skill/斜杠命令方式调用（例如 `/vulkan-learning-skill`），或直接说“开始系统学习 Vulkan 1.4”触发。

也可以直接提出完整学习请求：

```text
带我系统学习 Vulkan 1.4
```

课程不会因为普通 Vulkan 问答而自动启动。例如询问“VkDevice 是什么”、请求三角形 Demo 或排查 Validation 错误，都不属于本学习模式的触发条件。

学习过程中可使用：

```text
不知道
超时
跳过本题
跳过本阶段
暂停
继续学习
结束学习
```

## 项目结构

```text
vulkan-learning-skill/
├── SKILL.md                    # 触发边界与课程运行规则
├── agents/openai.yaml          # Codex UI 元数据
├── references/
│   ├── learning-path.md        # Stage 路线与状态模型
│   ├── teaching-method.md      # 提问、提示、跳过与恢复规则
│   ├── accuracy-baseline.md    # Vulkan 1.4 准确性基线
│   ├── coverage-index.md       # 核心对象双向覆盖索引
│   ├── stages/                 # Stage 0～9 教学脚本
│   └── knowledge-cards/        # 概念、对象、流程与演进卡
├── assets/diagrams/            # 教学信息图
└── tests/                      # 结构与完整课程通路测试
```

## 验证

运行全部测试：

```bash
python3 -m unittest discover -s tests -v
```

使用 Codex 自带的 Skill 校验器检查结构：

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

测试覆盖以下行为：

- Skill 显式触发与普通 Vulkan 问答不触发
- Stage 0～9 的完整课程路径
- 正常回答、不知道、超时与两级提示
- 跳过问题、跳过 Stage、暂停和恢复
- Stage、知识卡、覆盖索引与图表引用完整性
- Vulkan 1.4 Core 与扩展状态边界

## 准确性基线

教学内容以 Vulkan 1.4 为统一基准，并优先参考 [Khronos Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html)。

- Dynamic Rendering：Vulkan 1.3 起为 Core
- Synchronization2：Vulkan 1.3 起为 Core
- Timeline Semaphore：Vulkan 1.2 起为 Core
- Descriptor Buffer：`VK_EXT_descriptor_buffer`，不是 Vulkan 1.4 Core
- Mesh Shader：`VK_EXT_mesh_shader`，不是 Vulkan 1.4 Core
- Ray Tracing：KHR 扩展体系，不是 Vulkan 1.4 Core

传统 Render Pass、旧同步和旧提交模型只作为演进背景，不作为第一次学习的默认路径。

## 当前范围

当前版本对应 Foundation / Level 0，目标是在约 30～60 分钟内帮助初学者建立完整基础认知。后续可以在不加重基础路线的前提下扩展对象生命周期、现代渲染架构、GPU 底层机制、性能优化和渲染器设计。
