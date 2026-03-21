---
name: browser-relay-login-reuse
description: Reuse an already logged-in Chrome tab through OpenClaw Browser Relay, avoid re-entering credentials, and safely switch agent control to the correct tab.
---

# Browser Relay Login Reuse

Use this skill when the user has already logged into a website in Chrome and wants OpenClaw to continue from that existing session instead of logging in again.

## When To Use

Activate when the user says things like:
- "我已经登录了，你直接接管"
- "不要重复登录，复用我当前 Chrome 的登录态"
- "用 OpenClaw Browser Relay 控制这个标签页"
- "登录一次，以后你只复用"

Do not use this skill when:
- The user wants fully automated credential entry from scratch
- The workflow can use a dedicated managed browser profile instead of the user's real Chrome tab
- The site is public and does not need an authenticated session

## Goal

Attach to the user's existing Chrome tab, verify the correct tab is under control, and continue work without asking for account passwords.

## Core Rules

- Prefer session reuse over re-login.
- Do not ask the user for site passwords unless they explicitly insist and no safer method exists.
- Use `profile="chrome-relay"` only when the user is explicitly using the OpenClaw Browser Relay extension / toolbar-button attach flow.
- Keep only the intended tab attached. If another tab is attached, ask the user to detach it first.
- Treat OTP, SMS codes, captchas, biometric prompts, and payment confirmations as user actions.

## Standard Workflow

1. Confirm the target page is already logged in.
2. Ask the user to open the target tab in Chrome.
3. Ask the user to click the `OpenClaw Browser Relay` toolbar button on that tab until the badge shows `ON`.
4. Check attached tabs with the `browser` tool using `profile="chrome-relay"`.
5. Verify the attached tab URL/title matches the intended site.
6. If the wrong tab is attached, ask the user to turn `OFF` the wrong tab and `ON` the correct one.
7. Once the target tab is attached, continue normal browser automation on that `targetId`.

## Common Failure Cases

### `browser` tool times out

Likely causes:
- Gateway is unhealthy or disconnected
- The relay extension is not attached to any tab
- The user attached the wrong tab
- Extension relay configuration does not match the local OpenClaw gateway

Suggested checks:
- `openclaw gateway status`
- `openclaw gateway probe`
- `browser` tabs with `profile="chrome-relay"`
- Confirm the extension badge shows `ON` on the intended tab

### Attached tab is the wrong site

Symptoms:
- `browser tabs` returns `x.com`, another dashboard, or any page that is not the requested one

Resolution:
- Ask the user to detach the wrong tab
- Ask the user to attach only the target tab
- Re-run `browser tabs` and confirm the new `targetId`

### User wants passwordless long-term access

Clarify the model:
- The agent is not "remembering a password"
- The browser is reusing an existing authenticated session
- Long-term persistence depends on cookies, session lifetime, device trust, and site security policy

## Safety Notes

- Reusing a logged-in tab gives the agent access to everything that tab can access.
- Prefer a dedicated Chrome profile for agent-controlled work rather than the user's daily browsing profile.
- For sensitive actions, keep a human confirmation step.

## Example Tool Pattern

Use the browser tool like this:

```json
{
  "action": "tabs",
  "profile": "chrome-relay",
  "target": "host"
}
```

Then keep using the returned `targetId` for later snapshots and actions.

## Handoff Language

Good response style:
- State whether the relay is connected
- State which tab is actually attached
- Give the shortest next action for the user

Example:

> 当前 relay 已接上，但接管的是 X 标签页，不是目标文档页。请先把 X 页切到 OFF，再在目标页点扩展到 ON。

## Deliverable

Success means:
- No password was requested
- The correct logged-in tab is attached
- The agent can continue operating on the already authenticated page
