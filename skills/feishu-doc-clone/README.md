# Feishu Doc Cloner Skill V2.0

用于把受限、只读、禁止复制的飞书文档/知识库页面，尽量高保真地重建为新的可编辑飞书文档。

## 能力概览

- 优先走飞书原生读取与写回
- 在受限或格式缺失时切换浏览器截图 / OCR 风格重建
- 重建标题层级、正文、列表、表格、图片、公式
- 识别并复刻目录（TOC）与跳转语义
- 遇到权限不足时，主动暂停并提示用户补授权
- 支持分阶段执行与逐步验证

## 目录结构

- `SKILL.md`：主技能说明与调度规则
- `references/workflow.md`：分阶段执行路径
- `references/authorization-flow.md`：权限失败与恢复流程
- `references/testing-playbook.md`：模块化测试与验收节奏
- `references/format-fidelity.md`：格式保真规则
- `references/toc-jump-links.md`：目录与跳转处理
- `references/ocr-reconstruction-prompt.md`：截图重建提示模板
- `references/acceptance-checklist.md`：最终验收清单

## 推荐使用方式

适用于这些场景：

- 用户给出飞书 `docx` / `wiki` 链接，要求转成可编辑副本
- 用户直接发送导出 `zip`，其中包含 `Markdown` 与图片资源，需要恢复成新的飞书文档
- 直接 API 读取不完整，需要混合浏览器捕获与重建
- 需要尽量保留目录、跳转、表格、图片和公式
- 权限可能受限，需要明确授权提示和断点续作

## Zip 恢复工作流

当用户直接发送 `zip` 时，默认流程为：

1. 解压导出包
2. 找到主 `md`
3. 规范化编码和 Markdown
4. 为图片生成稳定文件名
5. 新建飞书文档
6. 写入 Markdown 主体
7. 上传并补回图片
8. 返回新创建的飞书文档链接

默认返回值：始终返回新创建文档的固定链接。

## 注意事项

- 目标是“语义高保真”，不是像素级复刻
- 内部锚点只在目标稳定可用时才创建，不伪造跳转
- 图片、媒体下载受限时，需要相关飞书 scope 补授权
- 复杂表格与公式可能仍需少量人工校对
