# Workflow

Use this decision flow whenever the user wants an editable clone of a read-only Feishu document.

## A. Identify source

### A1. Wiki link

1. Use `feishu_wiki` `get` with the wiki token.
2. Read `obj_token` and `obj_type`.
3. If `obj_type` is `docx`, continue with Docx flow.
4. If `obj_type` is not `docx`, explain the limitation and recover what is still possible through browser OCR.

### A2. Docx link

1. Extract `doc_token`.
2. Try `feishu_doc` `read`.

## B. Choose extraction path

### B1. Structured path

Use when `feishu_doc` returns readable content with acceptable fidelity.

1. Read source content.
2. Normalize into Markdown sections.
3. Check for missing tables, images, callouts, or obvious gaps.
4. If quality is good enough, create the output directly.

### B2. OCR fallback path

Use when permission, rendering, or fidelity issues make structured extraction insufficient.

1. Open the link with `browser.open` or `browser.navigate`.
2. Confirm the page is a document, not a login QR page or permission/interstitial page.
3. Wait for visible document content.
4. Use `browser.snapshot` to understand structure and interactive elements.
5. Use `browser.screenshot` for the whole page or sectional captures.
6. If the document is long, scroll progressively and capture overlapping sections.
7. Transcribe each section in order.
8. Merge sections and remove overlap duplicates.
9. Rebuild semantic structure:
   - headings
   - paragraphs
   - bullets
   - numbered lists
   - checklists
   - tables
   - quotes
   - code blocks
   - formulas
   - image captions

If step 2 shows a login barrier, stop OCR extraction and switch to an access-recovery path instead of pretending OCR failed.

## C. Table recovery

Tables are the main place where plain Markdown write-back is weak.

### C1. If structured read exposes table data

- Prefer native table recreation with `feishu_doc` table actions.

### C2. If OCR is the only path

- Reconstruct row/column layout conservatively.
- If the table is simple, create a native table.
- If the table is dense or ambiguous, either:
  - insert a simplified native table, or
  - note the uncertainty explicitly in the output summary.

## D. Image handling

If images are meaningful to the document:

1. Prefer original image resources if they are accessible.
2. Otherwise capture them from screenshots when feasible.
3. Reinsert them with `feishu_doc` upload/image actions when quality is acceptable.
4. Preserve nearby captions and figure ordering.
5. If reinsertion is not practical, mention that image placeholders were omitted.

## E. Formula handling

If formulas appear in the document:

1. Attempt semantic transcription into plain math text or LaTeX-like notation.
2. Keep formulas separated from body paragraphs.
3. If confidence is low, preserve the formula screenshot near the transcribed text.
4. Never silently flatten formulas into plain prose.

## F. Directory and jump-link handling

If the source page is a directory, TOC, or hub page:

1. Identify visible section links and their target titles.
2. Recreate a top-of-document navigation list in the new doc.
3. When supported, link each entry to the recreated section.
4. If target pages are separate source docs, either:
   - create corresponding cloned docs and link them, or
   - clearly mark unresolved targets.

## G. Output modes

### E1. Markdown mode

Return clean Markdown in the reply or save to a local file if requested.

Recommended title pattern:

- `# <original title>`
- add a short note only if OCR uncertainty is material

### E2. New Feishu document mode

1. Create a new doc with a title like `<original title> - 可编辑副本`.
2. Ensure the requester receives edit access.
3. Write main Markdown body.
4. Add tables and images afterward if needed.
5. Return the new doc link/token.

## H. Prompting heuristics for OCR reconstruction

When transcribing screenshots, prefer these rules:

- ignore browser chrome, toolbars, avatars, and comment sidebars
- keep original language unchanged unless the user asked for translation
- preserve heading levels only when visually clear; otherwise prefer conservative structure
- merge wrapped lines into natural paragraphs
- keep list numbering stable
- mark unreadable spans as `[OCR uncertain]` only when necessary

## I. Completion checklist

Do not finish until you have checked:

- source title captured
- section order preserved
- major lists preserved
- tables handled intentionally
- new doc created if requested
- user informed of any low-confidence areas
