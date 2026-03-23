# Workflow

Use this staged flow whenever the user wants an editable clone of a restricted Feishu document.

## A. Identify source

### A1. Wiki link

1. Use `feishu_wiki` to resolve the wiki node.
2. Read the underlying object type and token.
3. If the object is a document, continue with the native doc path.
4. If the object is not a document, explain the limitation and recover what is still possible through browser capture.
5. If API resolution fails, switch to browser-assisted inspection and mark the source as OCR-first.

### A2. Docx link

1. Extract the `doc_token` from the URL.
2. Use `feishu_doc` read operations first.

## B. Choose extraction path

### B1. Native path

Use when `feishu_doc` returns readable content with acceptable structure.

1. Read source content.
2. Normalize into a staged reconstruction plan.
3. Check for missing tables, images, formulas, TOC, callouts, or obvious gaps.
4. If quality is sufficient, create the output directly.
5. If a subset needs higher fidelity, keep the native result and patch only those sections with browser capture.

### B2. OCR fallback path

Use when permission, rendering, or fidelity issues make the native path insufficient.

1. Open the link with `browser` using a managed profile.
2. Confirm the page is a document, not a login or permission barrier.
3. Use `browser.snapshot` to understand the page structure.
4. Capture screenshots for visible sections.
5. For long pages, scroll progressively and capture overlapping sections.
6. Transcribe each section in order.
7. Merge sections and remove overlap duplicates.
8. Rebuild semantic structure:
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

If step 2 shows a login barrier, stop and follow `authorization-flow.md`.

## C. Rebuild by modules

### C1. Core text and heading tree

1. Recreate title.
2. Recreate heading hierarchy.
3. Recreate paragraphs and lists.
4. Validate section order before moving on.

### C2. Navigation and TOC

1. Detect TOC or sidebar navigation near the top or side.
2. Recreate a `目录` block.
3. Prefer heading-based navigation.
4. Add clickable links only when targets are stable.

### C3. Tables

1. Rebuild simple tables natively when possible.
2. For complex tables, preserve content first and mark approximation honestly.
3. If merge structure cannot be restored exactly, keep rows and columns readable instead of forcing a broken layout.

### C4. Images and media

1. Prefer original media reads when permitted.
2. Otherwise crop from screenshots if quality is acceptable.
3. Upload and insert with `feishu_doc` media operations.
4. Preserve nearby captions and ordering.

### C5. Formulas

1. Preserve formulas as readable math text when possible.
2. Add image fallback when confidence is low.
3. Never flatten formulas into prose silently.

## D. Output modes

### D1. Markdown mode

1. Return clean Markdown.
2. Keep tables as an intermediate representation only.
3. Mark uncertain OCR spans only when necessary.

### D2. New Feishu document mode

1. Create a new doc titled `<原标题> - 可编辑副本`.
2. Write the main draft.
3. Run module-specific refinement passes for TOC, tables, images, and formulas.
4. Return the new doc link or token.

## E. Completion gate

Do not finish until:

- source title is captured
- section order is preserved
- navigation is intentionally handled
- tables are readable or explicitly approximated
- image and formula handling is honest
- the final report states the extraction path and remaining gaps
