---
id: err-premature-destroy
type: error
stage: stage-13-validation-mindset
---
# 过早销毁仍在使用的对象
## 用户以为
CPU 侧函数返回了，这个对象就没人用了，可以删。
## 实际契约
对象必须存活到 GPU 最后一次使用之后；判断依据是 Fence 确认完成，而不是 CPU 函数返回。
## 正确心智模型
记录只是登记"使用清单"，真正使用发生在 GPU 执行时；销毁前先拿到"GPU 做完了"的收据。
## 对应 Validation 类别
对象生命周期与使用冲突检查（使用中对象被销毁）。
## 相关卡片
- [VkFence](../objects/vk-fence.md)
- [VkCommandPool](../objects/vk-command-pool.md)
- [VkDeviceMemory](../objects/vk-device-memory.md)
