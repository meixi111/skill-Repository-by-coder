---
name: feishu-doc-clone
description: Rebuild a Feishu document or wiki page into a new editable Feishu document when the source is read-only, inaccessible to direct editing, or needs to be duplicated with matching structure and content. Use when the user sends a Feishu docx/wiki link and asks for OCR extraction, screenshot-based transcription, Markdown export, or a same-format editable copy. Especially use when direct `feishu_doc` read/write is insufficient, permission is read-only, or the task requires combining browser screenshots, OCR, Markdown reconstruction, and Feishu document creation.
---

# Feishu Read-Only Doc Clone

Clone a Feishu document into an editable copy by combining direct document reads, browser-based screenshot OCR, Markdown reconstruction, and Feishu doc creation.

## Core rule

Prefer the cheapest and most structured path first:

1. Try structured extraction with `feishu_doc` or `feishu_wiki`.
2. If direct extraction is blocked, incomplete, or formatting-critical, switch to browser screenshot OCR.
3. Reconstruct Markdown or block structure.
4. Create a new editable Feishu doc for the requesting user.

Do not promise pixel-perfect fidelity. Aim for semantic fidelity:

- heading hierarchy
- paragraph order
- lists and checklists
- quotes and code blocks
- links
- images that can be reinserted
- tables recreated with `feishu_doc` table actions when needed

## Inputs to collect

Collect only what is necessary:

- source Feishu link: `docx` or `wiki`
- output mode: `markdown` or `new-feishu-doc`
- fidelity target: `content-first` or `layout-preserving`
- whether tables/images must be preserved

If the user does not specify output mode, default to `new-feishu-doc`.

## Workflow

Follow the full decision tree in `references/workflow.md`.

## Execution rules

### 1) Resolve the source type

- If the link is a Feishu wiki link, use `feishu_wiki` to resolve the underlying object.
- If it is a `docx` link, extract `doc_token` directly.

### 2) Attempt structured read first

- For `wiki`: call `feishu_wiki` `get`, then use returned `obj_token` with `feishu_doc` `read`.
- For `docx`: call `feishu_doc` `read`.
- If structured read succeeds and preserves enough structure, use that result as the base representation.

### 3) Trigger OCR fallback when needed

Use browser-based OCR when any of these are true:

- direct read fails due to permission or unsupported content
- direct read returns partial/incomplete content
- the user explicitly asks for screenshot/OCR-based recovery
- formatting elements must be preserved more faithfully than the direct read provides

If browser access lands on a Feishu login page instead of document content, treat that as an authentication barrier rather than a document parsing failure.

### 4) Browser OCR method

- Open the source link in the browser.
- First verify that the page is actual document content, not a login gate, permission request, or expired share page.
- Capture snapshots and screenshots of visible content.
- If the page is long, process it section by section in reading order.
- Extract text and structure from screenshots with multimodal reasoning.
- Preserve logical structure, not absolute page coordinates.
- Deduplicate repeated headers, floating toolbars, and sticky navigation.
- For image-heavy pages, keep a parallel asset list of image positions and captions.
- For formula-heavy pages, preserve formula location and pair OCR text with screenshot fallback.
- For table-heavy pages, reconstruct tables separately from running paragraph text.

### 5) Reconstruct output

For Markdown output:

- produce clean Markdown with headings, lists, quotes, code blocks, and links
- represent tables in Markdown only as an intermediate artifact
- note any uncertain OCR segments clearly

For Feishu doc output:

- create a new document owned by the requesting user
- write the reconstructed Markdown with `feishu_doc`
- if tables are important, create native Docx tables with `create_table` and `write_table_cells`
- upload and insert images when available and worthwhile
- if the source behaves like a directory page, recreate a table of contents with links or section anchors when the platform allows it; otherwise recreate a clickable section list near the top of the new doc
- if formulas cannot be recreated natively, insert the readable formula text plus a nearby formula image fallback

### 6) Report confidence honestly

At the end, summarize:

- whether direct read or OCR path was used
- which elements were preserved well
- which elements may need manual touch-up
- link or token of the new editable document if one was created

## Quality bar

Before finishing, verify:

- title matches or is clearly derived from source title
- major sections are present in correct order
- list nesting is reasonable
- links are preserved where visible
- tables are either recreated or clearly called out as approximated
- obvious OCR noise is removed

## Failure handling

If the source cannot be opened in browser or read by tools:

- explain which step failed
- distinguish among: login barrier, permission barrier, expired link, and parsing failure
- ask for one of: a public link, exported PDF, screenshots, temporary access, or user-browser attach flow
- if partial content was recovered, return that partial result instead of failing silently
