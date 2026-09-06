---
id: err-wrong-queue-family
type: error
stage: stage-13-validation-mindset
---
# 提交到不支持该工作的队列族
## 用户以为
Queue 就是 Queue，提交到哪个都行。
## 实际契约
命令缓冲只能在支持其内容类型的 Queue Family 对应的 Queue 上提交：图形命令需要 graphics family，计算命令需要 compute family。
## 正确心智模型
Queue Family 是能力分类；把图形命令交给不支持的队列，等于把外科手术排到牙科诊室。
## 对应 Validation 类别
提交时队列能力与命令类型匹配检查。
## 相关卡片
- [Queue Family](../objects/queue-family.md)
- [VkQueue](../objects/vk-queue.md)
- [命令提交流程](../flows/command-submit-flow.md)
