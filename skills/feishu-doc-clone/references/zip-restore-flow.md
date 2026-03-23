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

- Do not rely only on file size; choose the primary Markdown file using structure-aware heuristics.
- Repair encoding as far as practical with multi-encoding fallback and quality scoring.
- Preserve exported text faithfully, but improve obvious wrapper noise such as exported span tags and HTML entities.
- Use stable English filenames for uploaded images to avoid path encoding failures.
- Keep an explicit image reference map so images can be inserted closer to their source positions during later refinement.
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
ccessfully
- at least the referenced images are uploadable
- final reply contains the created Feishu doc link
