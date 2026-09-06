---
id: stage-10-lifecycle
title: 对象的生命周期
order: 10
previous: stage-09-vulkan14-modern
next: stage-11-pools
estimated_minutes: 12
---
# Learning Goal
解释 Vulkan 对象"创建 → 使用 → 销毁"的依赖链，以及为什么销毁顺序本身就是一份契约。
# Position in the Main Flow
`Application → [Create → Use → Destroy] → Frame Work`
# Prerequisite Recall
- Instance → PhysicalDevice → Device 的创建链。
- CommandBuffer 由 Pool 分配，提交给 Queue。
# Opening Question
Context: 你租的房子退租前得先把家具搬走，装修队拆墙前得确认没人还住在里面。Vulkan 对象也一样，"什么时候能拆"取决于"还有没有人用"。
Question: 如果应用在 GPU 还没执行完提交的命令时，就把命令里用到的 Buffer 销毁了，会发生什么？
Think time: 建议思考 20 秒，先说说谁在"用"这个 Buffer。
Hint 1: 命令记录时只是写了个"使用清单"，真正使用发生在 GPU 执行时。
Hint 2: CPU 已经放手了，但 GPU 那边的任务还排着队。
Reveal: GPU 稍后执行命令时访问的是已销毁对象的底层资源，这是未定义行为——销毁时机必须晚于最后一次 GPU 使用。
Bridge: 建立"对象存活要覆盖使用窗口"的直觉，下面看依赖链怎么排。
# Socratic Flow
## Q1
Context: 做一道需要多种食材的菜，采购、切配、下锅、收盘都有先后；Vulkan 对象的创建也有明显的先后。
Question: 为什么 VkDevice 必须先于 CommandPool 创建，而不能反过来？
Think time: 建议思考 20 秒，想想 Pool 是从谁那里分配出来的。
Hint 1: Pool 不是凭空存在的，它是某个逻辑环境下的资源。
Hint 2: CommandPool 属于 Device，Device 属于 PhysicalDevice 选定的环境。
Reveal: 对象按依赖链创建：Device 是 CommandPool 的宿主，宿主不存在就没有分配来源；销毁顺序则相反。
Bridge: 接到"创建顺序是依赖链的正序，销毁是倒序"。
Expected directions: 宿主-依附关系、依赖链正序创建。 If partial: 追问销毁该先删谁。 If misconception: 指出对象不是平级堆放，而是挂在宿主上。
## Q2
Context: 一场婚礼：请柬上写了酒店，宾客按请柬到场；如果酒店在婚宴开始前倒闭，请柬就成了废纸。
Question: CommandBuffer 里记录的"使用 Buffer"引用，在什么时间区间内要求 Buffer 保持存活？
Think time: 建议思考 20 秒，注意"记录"和"执行"是两个时刻。
Hint 1: 记录时只是把引用写进清单。
Hint 2: 从提交给 Queue 开始，到 Fence 确认 GPU 执行完为止。
Reveal: 命令引用的资源必须从提交起存活到 GPU 确认执行完成；中间销毁就是悬空引用。
Bridge: 接到"存活窗口由使用决定，不由记录决定"。
Expected directions: 存活窗口覆盖执行期。 If partial: 区分记录时刻与执行时刻。 If misconception: 强调 CPU 侧函数返回不代表 GPU 用完了。
## Q3
Context: 拆迁队拆除一栋楼前，要确认水电、燃气都关停，住户都搬走；顺序错了会出事故。
Question: VkDevice 销毁时，它名下还没销毁的 Pool、Buffer 会怎样？销毁顺序应该怎么排？
Think time: 建议思考 20 秒，从依赖链倒着想。
Hint 1: 依附者必须先于宿主消失。
Hint 2: 先销毁 Buffer/Pool 等子对象，最后销毁 Device 和 Instance。
Reveal: 销毁按依赖链倒序：子对象先死，宿主最后死；宿主销毁时存在未销毁的合法子对象是有条件的（部分子对象会随宿主自动清理），但显式倒序是最稳妥的心智模型。
Bridge: 完成"正序创建 → 倒序销毁"的完整链。
Expected directions: 倒序销毁、宿主最后。 If partial: 用依赖链提醒。 If misconception: 纠正"反正会自动清理所以无所谓"的态度。
# Reveal Rules
按"依赖链正序 → 存活窗口 → 倒序销毁"揭示；一次最多展示三张卡。
# Required Cards
- [VkInstance](../knowledge-cards/objects/vk-instance.md)
- [VkDevice](../knowledge-cards/objects/vk-device.md)
- [VkCommandPool](../knowledge-cards/objects/vk-command-pool.md)
- [VkBuffer](../knowledge-cards/objects/vk-buffer.md)
- [VkFence](../knowledge-cards/objects/vk-fence.md)
# Required Diagrams
- [核心对象关系总图](../../assets/diagrams/core-object-map.png)
# Checkpoint
Question: 为什么"对象创建顺序"和"销毁顺序"几乎总是相反？
Pass signals: 依赖链正序创建、倒序销毁；存活必须覆盖 GPU 使用窗口。
# Completion
用户能复述"创建按依赖正序、销毁按依赖倒序、存活窗口由 GPU 使用决定"。
# Transition
对象要按依赖倒序销毁，那有没有一类对象专门管理"批量生灭"？下一步看 Pool。
