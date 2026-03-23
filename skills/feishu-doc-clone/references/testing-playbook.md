# Testing Playbook

Validate each module before moving to the next one.

## Stage 1: Source resolution

Check:

- wiki links resolve to the correct underlying object when possible
- docx links yield the expected token or document target
- unsupported objects are classified honestly

Pass when:

- the clone path is correctly labeled as native, OCR, or hybrid candidate

## Stage 2: Native extraction

Check:

- title is captured
- major headings and section order are present
- obvious text loss is detected early

Pass when:

- the extracted structure is good enough to use as the base draft, or a clear reason exists to switch to hybrid/OCR

## Stage 3: Navigation restoration

Check:

- visible TOC or sidebar entries are captured
- TOC labels match recreated headings
- fake anchors are not invented

Pass when:

- heading-based navigation works, or clickable links are added only for stable targets

## Stage 4: Tables and media

Check:

- simple tables remain readable
- complex tables are marked for approximation or manual touch-up
- important images either reinsert successfully or are reported as blocked/omitted

Pass when:

- no table is silently corrupted and no important image is claimed without evidence

## Stage 5: Formula recovery

Check:

- formulas are separated from prose
- readable math text exists when possible
- screenshot fallback is attached when confidence is low

Pass when:

- formulas are readable and their uncertainty is explicit

## Stage 6: Final write-back

Check:

- title ends with `可编辑副本` unless user requested otherwise
- body order matches source
- duplicated sticky UI text is removed
- final status report lists preserved items and residual gaps

Pass when:

- the new doc is editable, structurally coherent, and honest about any remaining fidelity gaps

## Stage 7: Zip restore flow

Check:

- export zip extracts successfully
- primary markdown is detected
- encoding fallback produces readable UTF-8 output
- referenced images are copied to ASCII-safe names
- new Feishu doc is created
- markdown body writes successfully
- final reply returns the created doc link

Pass when:

- a user can send one zip file and receive one created Feishu doc link without extra manual reconstruction steps

## Recommended validation rhythm

After each development step:

1. run a focused self-check against the stage above
2. verify referenced tool names still match current OpenClaw tools
3. fix documentation drift before adding the next module
4. for zip restore changes, test with a real exported bundle before closing the task
