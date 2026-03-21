# skill-Repository-by-coder

个人维护的 OpenClaw / Agent Skills 仓库，重点放可复用、能落地、偏工程化的技能。

## Repository Structure

```text
skills/
  browser-relay-login-reuse/
    SKILL.md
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

## Design Principles

- **Security first**：优先复用登录态，不索取账号密码
- **Minimal surface**：只做当前任务需要的自动化，不扩大权限范围
- **Explicit control**：明确当前到底接管了哪个标签页
- **Reusable workflow**：把排障步骤和操作套路固化成 skill

## Maintenance Workflow

后续更新建议遵循标准 Git 流程：

```bash
git add .
git commit -m "feat(skill): update browser relay login reuse workflow"
git push
```

## README Convention

这个仓库的 README 采用程序员常见的文档风格：
- 先说明仓库用途
- 再列目录结构
- 对每个 skill 给出问题定义、适用场景和设计原则
- 修改后保持文档与 `SKILL.md` 同步
