# Acceptance Checklist

Use this checklist before declaring the clone complete.

## Core completeness

- source title is preserved or clearly derived
- all major sections are present
- section order matches the source
- no obvious missing middle chunk
- no duplicated sticky header or repeated screenshot overlap

## Structure fidelity

- heading levels are conservative and consistent
- ordered lists keep their numbering
- nested lists remain nested
- quotes, callouts, and code blocks are intentionally represented
- formulas are separated from prose and not silently flattened

## Navigation fidelity

- a `目录` block is recreated when the source has visible navigation
- TOC entries match actual section headings
- jump behavior is handled honestly: native links when possible, heading-based navigation otherwise
- multi-document index pages are represented intentionally rather than collapsed accidentally

## Table fidelity

- simple tables remain readable as tables
- dense tables are simplified intentionally, not corrupted silently
- approximated tables are explicitly marked when needed

## Media fidelity

- important images are preserved, reinserted, or intentionally omitted with a note
- captions stay attached to the correct image or figure

## Output quality

- OCR noise is cleaned up
- punctuation and whitespace are normalized enough to read naturally
- no browser chrome, side comments, or toolbar text leaks into the final doc
- final doc title ends with `可编辑副本` unless the user asks otherwise

## Final report

Report all of these briefly:

- extraction path used: structured / OCR / hybrid
- what was preserved well
- what still may need manual touch-up
- link or token of the new doc when created
