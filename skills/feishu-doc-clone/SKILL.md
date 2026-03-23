---
name: feishu-doc-clone
description: Clone a restricted, read-only, or copy-protected Feishu doc/wiki page into a new editable Feishu document with strong structure fidelity. Use when a user provides a Feishu docx/wiki link and wants OCR extraction, screenshot-based recovery, markdown export, an editable duplicate, TOC/navigation restoration, image/table/formula preservation, or explicit authorization handling when Feishu permissions block direct reads.
---

# Feishu Doc Cloner V2.0

Rebuild a restricted Feishu document into a new editable Feishu document by orchestrating Feishu APIs, browser capture, OCR-style reconstruction, TOC restoration, and staged write-back.

## Working stance

Follow these priorities in order:

1. Prefer existing capabilities over inventing new ones.
2. Prefer Feishu-native reads and writes over browser-only reconstruction.
3. Prefer structured extraction over OCR.
4. Prefer semantic fidelity over fake pixel perfection.
5. Pause and request user authorization as soon as a real permission barrier appears.

Target fidelity:

- heading hierarchy and section order
- TOC or directory reconstruction
- internal jump semantics handled honestly
- paragraphs, lists, quotes, code blocks, and links
- images reinserted when feasible
- tables rebuilt in readable structure
- formulas preserved as editable text plus visual fallback when needed
- callouts and emphasis restored conservatively

## Defaults

Collect only the minimum missing inputs:

- one source form:
  - source link: `docx` or `wiki`, or
  - export bundle: local `zip` containing Markdown and image assets
- output mode: `new-feishu-doc` by default, `markdown` if requested
- fidelity target: `content-first` or `layout-preserving`
- whether images, tables, formulas, and navigation must be preserved

If the user does not specify otherwise, create a new Feishu doc titled `<原标题> - 可编辑副本` and always return that created document link.

## References

Read only what the task needs:

- `references/workflow.md` for staged execution
- `references/authorization-flow.md` when access, token, or scope issues appear
- `references/format-fidelity.md` when tables, formulas, images, or visual structure matter
- `references/toc-jump-links.md` when the source has TOC, sidebar navigation, or section jumps
- `references/ocr-reconstruction-prompt.md` when screenshot/OCR recovery is required
- `references/testing-playbook.md` when validating step-by-step progress during development
- `references/acceptance-checklist.md` before finishing

## Execution contract

### 1. Resolve source type

- For a `wiki` link, resolve the underlying object with `feishu_wiki` when possible.
- For a `docx` link, extract the doc token directly.
- If API resolution fails, continue with browser-assisted inspection and treat the source as OCR-first.

### 2. Attempt native extraction first

- For a document page, use `feishu_doc` read operations first.
- If readable structure is returned with acceptable fidelity, use it as the primary source of truth.
- If native extraction is partial, preserve the good structured parts and fill the gaps with browser capture.

### 3. Detect authorization barriers early

Treat these as authorization events, not generic parsing failures:

- permission denied
- token expired or invalid
- media download denied
- drive/doc read scope missing
- browser shows login gate, expired share page, or access request interstitial

When that happens, stop advancing the pipeline and follow `references/authorization-flow.md`.

### 4. Trigger browser recovery only when justified

Use browser capture when any of these are true:

- native read fails or is incomplete
- the source formatting matters more than plain structured text
- images, formulas, tables, or navigation are not preserved well enough by the API path
- the user explicitly asks for screenshot/OCR-style reconstruction

Use managed browser profiles for Feishu work, not relay, unless the user specifically requires their logged-in Chrome session.

### 5. Reconstruct in stages

Stage the clone in this order:

1. title and heading tree
2. body paragraphs and lists
3. TOC or directory block
4. tables
5. images and captions
6. formulas and formula screenshots
7. final cleanup and overwrite pass

Do not wait until the end to validate. After each stage, check the relevant items in `references/testing-playbook.md`.

### 6. Write back natively first, then escalate to code if needed

- Try `feishu_doc` create/write operations first.
- Refine with append, insert, update, table, and media operations as needed.
- If built-in tools can read but cannot reliably create or write, switch to the official user-token script path in `references/user-token-flow.md`.
- Rebuild navigation honestly: native heading navigation first, clickable links only when stable targets are available.
- Never fabricate anchors or pretend internal jumps work when they are not guaranteed.

### 7. Report status clearly

After each major stage, report concise progress.

At completion, report:

- extraction path used: native / OCR / hybrid
- what preserved well
- what may still need manual touch-up
- output document link or token
- any authorization gaps that blocked full fidelity

## Failure handling

If cloning cannot complete, distinguish clearly among:

- login barrier
- permission barrier
- expired token or share link
- unsupported object type
- partial extraction only
- media read failure

Then ask for the smallest unblocker: temporary access, a refreshed link, required Feishu scopes, screenshots, or approval to continue after authorization.

## Tool mapping

Use the current OpenClaw tool names:

- resolve wiki nodes: `feishu_wiki`
- read or write docs: `feishu_doc`
- create or rebuild tables: `feishu_doc`
- upload images or files: `feishu_doc`
- browser inspection and screenshots: `browser`
hu_doc`
- create or rebuild tables: `feishu_doc`
- upload images or files: `feishu_doc`
- browser inspection and screenshots: `browser`
