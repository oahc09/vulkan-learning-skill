---
id: stage-14-frame-graph-motivation
title: 为什么需要渲染图
order: 14
previous: stage-13-validation-mindset
next: stage-15-frame-graph-model
estimated_minutes: 12
---
# Learning Goal
理解当一帧包含许多渲染步骤时，手工管理 Barrier 与资源状态的组合爆炸问题，引出渲染图的动机。
# Position in the Main Flow
`一帧 = 多个 Pass → [Pass 之间全是依赖] → 手工标注不可扩展`
# Prerequisite Recall
- Barrier/DependencyInfo 声明执行与内存依赖。
- 图像访问前必须处于要求的 layout。
- 现代主线是 Dynamic Rendering 与 Synchronization2。
# Opening Question
Context: 做一道菜时手写两步顺序没问题；办一场 30 道菜的宴席，每道菜之间谁等谁，靠脑子记就要出错。
Question: 一帧里有 GBuffer、阴影、光照、后处理等十几个步骤，手工为每对依赖写 Barrier 和 layout 转换，会先在哪一方面崩掉？
Think time: 建议思考 20 秒，想想步骤数增长时"两两关系"怎么涨。
Hint 1: 依赖关系的数量按步骤数的平方级增长。
Hint 2: 崩的不只是数量，还有"改一步、全线重标"的维护。
Reveal: 手工标注的数量与联动成本随步骤组合爆炸，且 barrier 标注过松拖性能、过紧错渲染；于是思路转向"声明这一帧要做什么，让程序推导依赖"。
Bridge: 建立"声明式帧描述"的需求，即渲染图的动机。
# Socratic Flow
## Q1
Context: 公司出差报销：你不逐条填每张发票与预算科目的关系，而是按流程提交，系统自动算。
Question: 如果应用只声明"Pass A 写入 Image X，Pass B 读取 Image X"，哪些信息可以被自动推导出来？
Think time: 建议思考 20 秒，想想 Barrier 到底表达的是什么。
Hint 1: Barrier 的核心是"生产者-消费者"关系。
Hint 2: 写-读关系一确定，stage/access 范围和 layout 转换就确定了。
Reveal: 从"谁写谁读"可以推导出所需的 Barrier、layout 转换、资源何时可以回收——这正是渲染图做的事：把依赖推导自动化。
Bridge: 接到"声明资源流向，推导同步"。
Expected directions: 自动推导 Barrier 与生命周期。 If partial: 区分声明与推导。 If misconception: 纠正"渲染图是新的 Vulkan API"的想法。
## Q2
Context: 装修改一面墙，图纸一改，水电、家具清单自动联动更新；手工台账就得全重抄。
Question: 渲染图对"改一帧结构"这件事意味着什么？加一个后处理 Pass 时要改多少同步代码？
Think time: 建议思考 20 秒，对比手工 Barrier 与声明式。
Hint 1: 新 Pass 只声明自己的读写。
Hint 2: 依赖推导交给图，不再手写它与所有相邻 Pass 的 Barrier。
Reveal: 声明式下新增 Pass 只需声明读写集合，相关 Barrier 与生命周期由图自动纳入；手工方案则要人工重排一串同步。
Bridge: 完成"组合爆炸 → 声明式推导"的动机闭环。
Expected directions: 增量修改成本低。 If partial: 回到平方级增长。 If misconception: 指出声明本身仍要准确，图不猜意图。
## Q3
Context: 高速公路限速：限得太宽挡不住危险，限得太窄谁都跑不动；Barrier 范围也一样。
Question: 手工标注 Barrier 时，"范围写宽一点求稳"和"写窄一点求快"各有什么风险？这如何说明手工方案的两难？
Think time: 建议思考 20 秒，从正确性和性能两端想。
Hint 1: 写宽了：等待范围扩大，并行度下降。
Hint 2: 写窄了：漏掉真实依赖，渲染错误甚至未定义行为。
Reveal: 手工方案在"过松损性能"与"过紧错渲染"之间反复权衡，且每处标注都要人维护；自动推导让范围恰好覆盖真实依赖，两难消解。
Bridge: 完成"正确性、性能、维护三重动机"。
Expected directions: 两难与自动推导的解法。 If partial: 用限速类比。 If misconception: 强调推导的边界仍是声明的准确性。
# Reveal Rules
按"组合爆炸 → 可推导的信息 → 维护收益"揭示；一次最多展示三张卡。
# Required Cards
- [Frame Graph](../knowledge-cards/concepts/frame-graph.md)
- [Pipeline Barrier](../knowledge-cards/objects/pipeline-barrier.md)
- [VkDependencyInfo](../knowledge-cards/objects/vk-dependency-info.md)
# Required Diagrams
- [Fence / Semaphore / Barrier 对比](../../assets/diagrams/synchronization-map.png)
# Checkpoint
Question: 渲染图解决的是"写更多同步代码"还是"不写同步代码"？
Pass signals: 都不是——是把同步从手工标注变成从声明自动推导；正确性靠声明准确。
# Completion
用户能说出手工同步的组合爆炸问题与"声明 → 推导"的转向。
# Transition
动机明确了，下一阶段看渲染图内部到底怎么工作。
