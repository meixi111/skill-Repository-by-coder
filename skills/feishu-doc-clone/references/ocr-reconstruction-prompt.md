# OCR Reconstruction Prompt Template

Use this prompt pattern mentally or adapt it when reconstructing a document from screenshots.

## Core prompt

You are reconstructing a readable, editable Feishu document from screenshots of a source document.

Goal: preserve semantic structure and navigation, not pixel-perfect layout.

Output requirements:

- keep the original language
- preserve title and heading hierarchy conservatively
- preserve section order
- preserve ordered and unordered lists
- preserve tables as readable reconstructed tables
- preserve image captions and formula placement
- reconstruct any visible directory or table of contents near the top
- remove browser UI, side comments, toolbars, avatars, timestamps, and sticky elements
- deduplicate repeated content across overlapping screenshots
- use short uncertainty markers only when meaning is unclear

## Section-by-section prompt

For each screenshot chunk, infer these fields before writing the final markdown:

1. page role: body / toc / table / image section / formula section / code block
2. heading level if any
3. body text
4. list structure
5. table structure
6. image caption
7. likely overlap with previous screenshot

Then merge the chunk into the growing document.

## TOC-specific prompt

If the screenshot shows a directory or navigation list:

- extract the list entries in order
- preserve numbering like `1`, `1.1`, `2.3` when visible
- match entries against later section titles
- rebuild a `## 目录` section near the top of the output
- prefer real heading text over sidebar-only abbreviations

## Table-specific prompt

If the screenshot shows a table:

- identify header row first
- identify row boundaries conservatively
- preserve cell meaning over exact spacing
- if merged cells are ambiguous, flatten them into the nearest readable structure
- mark with `[table structure approximated]` only if needed

## Formula-specific prompt

If the screenshot shows formulas:

- isolate formulas from nearby prose
- preserve symbols, superscripts, subscripts, fractions, and operators when visible
- if confidence is partial, keep a short note `[formula needs manual check]`

## Merge rules

After processing all screenshots:

- merge overlapping text spans
- remove duplicated headings and repeated paragraph starts
- ensure TOC entries match final heading text
- ensure heading order is monotonic and sensible
- ensure lists remain nested correctly

## Final output shape

Return:

1. title
2. optional `目录`
3. reconstructed body
4. short note listing any low-confidence areas only if material
