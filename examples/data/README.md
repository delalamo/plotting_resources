# Saved reference inputs

`inputs/` preserves the relative paths expected by the reference renderers:

- `data.json`: repository example arrays and uncertainty values.
- `emphasis-examples/data.json`: saved illustrative focus/reference series.
- `urban-style-samples/`: extracted data, source credits and the original workbook.
- `originals/`: original reference artwork, kept for comparison.
- `s3-design-study/cobalt-brick-gold/`: earlier R1-era comparison images, kept for history (not read by the R2 renderers).
- `note-size-study/baseline-article-layout.json`: the fixed geometry used for the type-size study.

These are inputs and provenance, so they belong in Git even when a required input
is an image or workbook. Source credits and upstream licenses remain applicable.
