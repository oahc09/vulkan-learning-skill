---
id: stage-13-validation-mindset
title: 验证层思维
order: 13
previous: stage-12-frames-in-flight
next: stage-14-frame-graph-motivation
estimated_minutes: 12
---
# Learning Goal
把 Validation 理解为"显式契约的运行时检查器"，建立"错误类别 → 根因 → 正确心智模型"的思维方式。
# Position in the Main Flow
`Application 的每一步 → [Validation 检查契约] → 合法则交给 Driver`
# Prerequisite Recall
- 显式 API 意味着正确性责任在应用。
- 存活窗口、绑定完整性、同步标注都是契约。
# Opening Question
Context: 显式 API 像一份细致的租房合同，条款不写清楚，房东（驱动）默认"你自己负责"。可合同太长，人总有疏漏。
Question: 如果驱动按合同"不检查、出错后果自负"，开发者拿什么在不读驱动源码的情况下发现自己的疏漏？
Think time: 建议思考 20 秒，想想有没有一位"只看合同不参与施工"的角色。
Hint 1: 这个角色不参与渲染，只对照规范条款逐条核对应用的每一步。
Hint 2: 它就是 Vulkan 的 Validation Layer（Vulkan 1.3 起 Core 内建）。
Reveal: Validation 以旁路方式对照规范检查每次调用，发现违约就输出 VUID 编号与解释；它不改变渲染行为，只把"未定义行为"提前变成"可读的错误报告"。
Bridge: 建立"契约 → 检查器 → 错误类别"的思维入口。
# Socratic Flow
## Q1
Context: 体检报告不治病，但告诉你哪个指标越界；Validation 的输出同理。
Question: 看到一条 Validation 消息说"VUID-vkCmdDraw-None-None：使用的 DescriptorSet 未绑定"，正确的反应是什么？
Think time: 建议思考 20 秒，把编号当什么、把描述当什么。
Hint 1: 编号是条款号，不用背；描述才是案情。
Hint 2: 回到心智模型：Shader 的槽位在绘制前要接好线。
Reveal: 读取消息描述找到违反的契约（这里是"绑定完整性"），回对应心智模型修复，而不是搜编号抄答案；每类错误背后是一个被忽略的契约。
Bridge: 接到"错误卡：按类别积累契约知识"。
Expected directions: 读描述、回到契约。 If partial: 追问为什么不背编号。 If misconception: 纠正"复制错误信息搜索补丁"的用法。
## Q2
Context: 检查员只在现场核对图纸与施工，不替你施工；同样 Validation 只对照规范。
Question: 为什么不能养成"依赖 Validation 报错来写代码"的习惯？它检查不到什么？
Think time: 建议思考 20 秒，规范之外还有哪些层面。
Hint 1: 它核对的是"是否违反规范条款"，不是"这样写是不是好设计"。
Hint 2: 性能问题、合法但糟糕的资源用法、平台差异，它基本不管。
Reveal: Validation 保证"合法"，不保证"高效"与"合理"；同步标注过松、内存滥用往往合法但低效。正确习惯是先建心智模型，Validation 作为兜底检查员。
Bridge: 完成"契约学习为主、Validation 兜底"的定位。
Expected directions: 合法 ≠ 高效合理。 If partial: 举一个合法但低效的例子。 If misconception: 指出"开着 Validation 调到没报错"不等于写对了架构。
## Q3
Context: 会计对账：不是记账出了问题才对账，而是定期对账防止问题。把 6 类高频违约过一遍，就是在"对账"。
Question: 回忆一下：销毁时机、绑定、同步、layout 各自对应的契约分别是什么？
Think time: 建议思考 20 秒，逐个对应前面 Stage 的模型。
Hint 1: 销毁对应存活窗口；绑定对应描述符接线；同步对应执行与内存依赖。
Hint 2: layout 对应"图像当前处于哪种可访问状态"的声明。
Reveal: 销毁过早违反存活窗口，未绑定违反绑定完整性，漏同步违反依赖声明，layout 错误违反图像状态契约；这些类别都在 Error Card 中沉淀。
Bridge: 完成"错误类别 ↔ 心智模型"的对照表。
Expected directions: 四类契约各归其位。 If partial: 用对应 Stage 的模型提示。 If misconception: 强调每条 Validation 消息背后是一份契约而非一句咒语。
# Reveal Rules
按"检查员定位 → 读描述不背编号 → 合法不等于合理 → 类别对照"揭示；一次最多展示三张卡。
# Required Cards
- [描述符未绑定](../knowledge-cards/errors/err-descriptor-not-bound.md)
- [错误队列族提交](../knowledge-cards/errors/err-wrong-queue-family.md)
- [图像 Layout 不匹配](../knowledge-cards/errors/err-image-layout-mismatch.md)
- [同步缺失](../knowledge-cards/errors/err-missing-sync.md)
- [过早销毁](../knowledge-cards/errors/err-premature-destroy.md)
- [Shader 输入不匹配](../knowledge-cards/errors/err-shader-input-mismatch.md)
# Required Diagrams
- [核心对象关系总图](../../assets/diagrams/core-object-map.png)
# Checkpoint
Question: Validation 在整个"应用 → 驱动"链路里扮演什么角色，它的能力边界在哪？
Pass signals: 对照规范的旁路检查器；把未定义行为变成可读报告；不保证性能与架构合理性。
# Completion
用户能把高频错误映射回契约与心智模型，而不是背消息。
# Transition
对象、Pool、在飞帧、契约检查都齐了。既然一帧的正确性要靠手工标注同步，那能不能让"图"替我们推导？进入 Level 2 的第一问。
