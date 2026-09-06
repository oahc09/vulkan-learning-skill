---
id: err-missing-sync
type: error
stage: stage-13-validation-mindset
---
# 同步缺失
## 用户以为
命令按顺序提交，执行自然有序，不用额外标注。
## 实际契约
跨提交的衔接需要 Semaphore，提交内的资源依赖需要 Barrier/DependencyInfo；同步是显式声明，不是默认行为。
## 正确心智模型
GPU 各部分并行推进，"谁先谁后、数据何时可见"必须由应用写明；没写的依赖等于不存在。
## 对应 Validation 类别
同步原语使用合法性检查（部分场景 Validation 可提示缺失，更多要靠同步验证工具）。
## 相关卡片
- [VkSemaphore](../objects/vk-semaphore.md)
- [Timeline Semaphore](../objects/timeline-semaphore.md)
- [一帧渲染流程](../flows/frame-rendering-flow.md)
