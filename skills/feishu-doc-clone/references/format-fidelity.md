# Format Fidelity Rules

Use these rules when the user cares about format, structure, and readability more than raw text extraction.

## Fidelity order

Preserve in this priority order:

1. title and section hierarchy
2. section order
3. table of contents / directory structure
4. list nesting and numbering
5. callouts, quotes, code blocks
6. tables
7. images and captions
8. inline emphasis and spacing details

Do not chase pixel-perfect layout if it harms semantic clarity.

## Heading mapping

Map visually obvious title levels conservatively.

- page title -> `#`
- major section -> `##`
- subsection -> `###`
- deeper levels only when clearly visible and consistent

If the source hierarchy is ambiguous, flatten one level rather than inventing a deep tree.

## Paragraph rules

- Merge line wraps into natural paragraphs.
- Preserve blank lines between sections.
- Keep short standalone lines only if they are labels, captions, or checklist items.
- Remove duplicated sticky headers, floating menus, comment fragments, and toolbar text.

## List rules

- Preserve ordered vs unordered lists.
- Preserve numbering if visible.
- Preserve nesting depth when indentation is visually clear.
- Convert faux bullets like `•`, `·`, `-` into a normalized markdown list.
- Convert checkbox-like markers into task-list style only if the checked state is visible.

## Callouts and quotes

If a block is visually distinct but the exact Feishu style is unavailable:

- use blockquote syntax for notes or quoted passages
- prefix with a short label when helpful, such as `> Note:` or `> Warning:`

## Code blocks

If text is monospace, aligned, or framed like code:

- preserve as fenced code blocks
- do not aggressively reflow lines inside code
- keep indentation exactly where readable

## Table rules

Use the least lossy representation available.

### Simple tables

For simple tables with clear columns:

- reconstruct as a markdown table
- normalize obvious OCR whitespace
- preserve header row if visible

### Complex tables

For dense or merged-cell tables:

- preserve row order
- preserve column meaning over visual width
- if exact structure is uncertain, add a short note like `[table structure approximated]`
- prefer a readable simplified table over a broken exact-looking one

## Images and captions

- Preserve image order relative to nearby sections.
- Keep captions immediately below the relevant image when possible.
- If the image cannot be reinserted, keep a placeholder note such as `[Image omitted: figure about ...]`.

## Formulas

- Keep formulas on their own line when they are displayed equations.
- Preserve symbols exactly when confidence is high.
- If confidence is medium, pair readable math text with a note or screenshot fallback.
- Never silently paraphrase equations into prose.

## OCR uncertainty policy

Only mark uncertainty when it materially affects meaning.

Use short tags:

- `[OCR uncertain]`
- `[table structure approximated]`
- `[formula needs manual check]`

Do not litter the output with warnings for minor punctuation uncertainty.
