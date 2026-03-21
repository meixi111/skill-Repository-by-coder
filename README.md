# skill-Repository-by-coder

个人维护的 OpenClaw / Agent Skills 仓库，重点放可复用、能落地、偏工程化的技能。

## Repository Structure

```text
skills/
  browser-relay-login-reuse/
    SKILL.md
  feishu-doc-clone/
    SKILL.md
    references/
      workflow.md
```

## Skills

### `browser-relay-login-reuse`

用于复用用户已经登录好的 Chrome 标签页，通过 OpenClaw Browser Relay 接管目标标签，避免重复输入账号密码。

**解决的问题：**
- 用户已经在 Chrome 登录完成，Agent 继续接管操作
- 避免让 Agent 保存明文密码
- 明确 `chrome-relay` 模式下的接管、排障与安全边界

**适用场景：**
- Feishu / X / 站点后台 / 已登录 SaaS 页面
- 用户明确要求“我登录一次，你后续只复用”

### `feishu-doc-clone`

用于把只读、受限或需要复制的 Feishu 文档 / Wiki 页面重建成新的可编辑文档。

**解决的问题：**
- 原始 Feishu 文档只读，不能直接编辑
- API 直读失败、内容不完整，或格式保真要求较高
- 需要结合结构化读取、浏览器截图、OCR 和文档重建完成复制

**适用场景：**
- Feishu wiki/docx 页面复制
- OCR 转写与 Markdown 导出
- 只读文档重建为新的可编辑副本

## Design Principles

- **Security first**：优先复用登录态，不索取账号密码
- **Structured-first**：优先使用结构化 API，必要时再走浏览器 OCR 回退
- **Explicit control**：明确当前到底接管了哪个标签页、使用哪种数据提取路径
- **Reusable workflow**：把排障步骤和操作套路固化成 skill

## Maintenance Workflow

后续更新建议遵循标准 Git 流程：

```bash
git add .
git commit -m "feat(skill): update skill workflow"
git push
```

## README Convention

这个仓库的 README 采用程序员常见的文档风格：
- 先说明仓库用途
- 再列目录结构
- 对每个 skill 给出问题定义、适用场景和设计原则
- 修改后保持文档与 `SKILL.md`、`references/` 同步
