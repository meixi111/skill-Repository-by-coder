# TOC and Jump-Link Reconstruction

Use this guide when the source document has a visible directory, table of contents, side navigation, or hub-style section list.

## Goal

Recreate navigation semantics, not browser-specific behavior.

The cloned Feishu doc should let the reader:

- understand the document outline quickly
- jump to major sections when the platform supports it
- still use the outline even when native anchors are unavailable

## Detect a TOC-like structure

Treat a block as a TOC or navigation list when most of these are true:

- it appears near the top of the document
- items are short section-like titles
- numbering resembles chapter structure such as `1`, `1.1`, `2.3`
- items match later section headings
- the page visually presents the list as navigation rather than body prose

## Reconstruction strategy

### Mode A: Native heading navigation only

Use when Feishu anchor behavior is limited or uncertain.

1. Rebuild the document with clean heading levels.
2. Add a `## 目录` block near the top.
3. List section titles in reading order.
4. Use the exact heading text that appears later in the document.

This is the safest default because Feishu's document outline can often provide the effective jump experience from headings alone.

### Mode B: Clickable link list

Use when the platform and output surface support stable internal links or when external section links are appropriate.

1. Recreate the `目录` block as a list of links.
2. Point each item to the recreated section if stable anchors are available.
3. If the source references other pages, link to the cloned target docs instead of the original read-only pages.

Do not fabricate fake anchors.

## Heading naming rules

- Match the source heading text closely.
- Keep numbering if the source uses numbering.
- Avoid minor OCR drift between TOC entry and section heading.
- If needed, normalize whitespace and punctuation so TOC text and heading text match exactly.

## Multi-document hub pages

If the source behaves like a directory page pointing to multiple child docs:

### Option 1: Single-document clone

Use when the user wants one consolidated editable copy.

- keep a top `目录` section
- represent child pages as major sections in one cloned doc
- mark cross-page boundaries clearly

### Option 2: Split clone set

Use when the user wants fidelity to the original document set.

- clone each child page into its own new document
- create an index document at the top
- link index entries to the cloned child docs

## Side navigation cleanup

When extracting from browser screenshots:

- keep the navigation labels
- remove avatars, comment counts, edit buttons, and floating controls
- deduplicate repeated section labels that appear both in sidebar and body

## Failure mode handling

If you cannot guarantee stable jump links:

- preserve the outline using headings
- add a `目录` list without fake links
- mention in the final report that heading-based navigation was preserved but native anchors were not guaranteed
