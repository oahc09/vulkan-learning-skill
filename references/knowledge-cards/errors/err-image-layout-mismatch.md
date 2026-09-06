---
id: err-image-layout-mismatch
type: error
stage: stage-13-validation-mindset
---
# 图像 Layout 不匹配
## 用户以为
图像数据在那里，随时可读写。
## 实际契约
每次访问图像前，图像必须处于该访问类型要求的 layout（如颜色附件、采样源、传输目标），切换 layout 必须通过显式依赖声明。
## 正确心智模型
Layout 是图像"当前可被怎样使用"的状态标签；访问方式变了，就要先声明一次状态转换。
## 对应 Validation 类别
访问时 layout 与要求 layout 不一致的检查。
## 相关卡片
- [VkImage](../objects/vk-image.md)
- [Pipeline Barrier](../objects/pipeline-barrier.md)
- [VkDependencyInfo](../objects/vk-dependency-info.md)
