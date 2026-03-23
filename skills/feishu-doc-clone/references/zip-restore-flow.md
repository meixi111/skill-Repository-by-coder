# Zip Restore Flow

Use this flow when the user sends a Cloud Document Converter export bundle, usually a `zip` containing Markdown plus image assets.

## Trigger conditions

Use this path when:

- the user sends a local `zip` export
- the export contains one or more `.md` files and an image folder
- direct Feishu reading is blocked, low quality, or unnecessary because an exported bundle already exists

## Goal

Turn `zip -> markdown + images -> new editable Feishu doc` into a repeatable, low-friction workflow.

## Steps

1. Extract the zip to a working directory.
2. Find the primary Markdown file.
3. Decode it with best-effort encoding fallback.
4. Normalize Markdown into UTF-8.
5. Copy images into stable ASCII-safe filenames.
6. Create a new Feishu document.
7. Write the normalized Markdown body.
8. Upload the exported images.
9. Return the created Feishu document link.

## Script entry

Use `scripts/prepare_export_bundle.py` first.

Example:

```bash
python scripts/prepare_export_bundle.py <bundle.zip> --out-dir <working-dir>
```

The script produces:

- `normalized.md`
- `normalized-images/`
- `manifest.json`

## Restoration rules

- Prefer the largest Markdown file as the primary entry when the bundle contains multiple `.md` files and no clearer signal exists.
- Preserve exported text faithfully, even if the source export contains encoding noise. Note that the noise came from the export, not the restore pipeline.
- Use stable English filenames for uploaded images to avoid path encoding failures.
- Always create a new Feishu document and return its link.

## User-visible output contract

At completion, always return the created Feishu document link and use that link as the stable output for the rest of the task.

## Validation checklist

- zip extracts successfully
- normalized markdown exists
- image files are copied to ASCII-safe names
- Feishu doc creation succeeds
- markdown body writes successfully
- at least the referenced images are uploadable
- final reply contains the created Feishu doc link
