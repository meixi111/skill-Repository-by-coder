# User Access Token Flow

Use this path when OpenClaw's built-in Feishu doc tools can read but cannot create, write, or manage the target document reliably.

## Goal

Switch from tool-only execution to Feishu official user-token execution while keeping the same staged clone workflow.

## When to trigger

Use the code path when any of these happen:

- `feishu_doc` can read but `create`, `write`, or `append` returns errors
- the target page is a wiki wrapper and direct write-back is unstable
- the clone requires user-level write behavior documented by Feishu official APIs
- the user explicitly asks to use `user_access_token`

## Required inputs

Collect or derive these inputs:

- `app_id`
- `app_secret`
- one of:
  - OAuth authorization `code`
  - `refresh_token`
- domain: `feishu` or `lark`

Recommended environment variables for scripts:

- `FEISHU_APP_ID`
- `FEISHU_APP_SECRET`
- `FEISHU_AUTH_CODE`
- `FEISHU_REFRESH_TOKEN`

## Script entry

Use `scripts/feishu_user_token.py` to obtain or refresh a `user_access_token`.

### Authorization code exchange

```bash
python scripts/feishu_user_token.py --mode authorization_code
```

### Refresh token exchange

```bash
python scripts/feishu_user_token.py --mode refresh_token
```

## Resume policy

After acquiring `user_access_token`:

1. re-resolve the source `wiki` or `docx`
2. verify target document identity
3. retry target creation or write-back with the user-token code path
4. continue module by module instead of restarting the whole clone

## Testing checklist

Before using the token in a full clone:

- script `--help` works
- authorization-code mode rejects missing code with a clear error
- refresh-token mode rejects missing refresh token with a clear error
- real exchange returns a JSON body containing `user_access_token`

## Notes

- Do not log secrets in clear text.
- Prefer refresh-token flow for repeatable automation once the first consent is complete.
- If document permission still fails after token exchange, ask the user to add the OpenClaw app as a document application and grant edit or manage access.
