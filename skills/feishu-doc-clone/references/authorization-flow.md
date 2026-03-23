# Authorization Flow

Use this guide whenever Feishu access, token, or scope issues block cloning.

## Treat these as authorization events

Stop the clone pipeline when any of these appear:

- Feishu API returns permission denied
- token expired, invalid, or unauthorized
- document read works but media download fails
- wiki resolution works but underlying doc read fails due to scope
- browser lands on login page, access request page, or expired share page

Do not describe these as OCR failures or parsing failures.

## Minimum user-facing response

Tell the user three things clearly:

1. what operation failed
2. which permission or access path is missing
3. what smallest action will unblock the task

Suggested wording:

- 当前操作需要您的飞书授权后才能继续。
- 失败步骤：`<读取文档 / 下载图片 / 解析 wiki / 创建新文档>`
- 可能缺失的权限：`<scope 或访问权>`
- 请先完成授权，然后我继续从当前阶段往下执行。

## Scope mapping

When the failure touches these paths, ask for the matching scopes first:

- document media or image download -> `docs:document.media:download`
- document content read -> `docs:doc`
- drive-backed resource read chain -> `drive:drive:readonly`

If the platform returns a more specific scope name, report that exact name.

## What to ask the user to do

Prefer the smallest unblocker:

- grant the app access in the Feishu developer console
- provide a refreshed accessible link
- temporarily grant document access
- re-authorize the account if token expired
- if browser-based access is needed, approve the browser attach/login step

## Resume policy

After authorization is restored:

- resume from the failed stage instead of redoing the whole pipeline
- keep already recovered text and structure
- retry the blocked operation first
- only fall back to screenshot capture if the authorized API path still cannot provide enough fidelity

## Progress reporting

When authorization blocks work, send a concise status update such as:

- 已完成文档结构提取，当前卡在图片下载授权。
- 需要补开 `docs:document.media:download` 后继续。

## Never do these

- do not hide permission problems behind vague "读取失败"
- do not claim images or tables were preserved when their read path was blocked
- do not ask for broad re-authorization if one specific scope is enough
