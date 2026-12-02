# Reference gallery (R2)

These 16 figures were reviewed in the R1 style and re-rendered in the R2 style on 2 December 2026. Every figure is drawn with the `plotting_resources` helpers (`figure`, `line`, `end_labels`, `emphasis_lines`, `bars`, `grouped_bars`, `lollipop`, `stacked_bars`, `area`, `radar`, `panel_title`, `finish`, `export`). They read the package's live [R2 settings](../../src/plotting_resources/selected_style.json), so style changes in the library carry through. For a new figure, start from the [R2 starters](../../templates/README.md).

Run `python examples/reference_gallery/render.py` from the repository root after [installation](../../docs/setup.md). Add `--minimal` for white backgrounds and no figure title, subtitle, source or notes. Both modes retain axis/panel labels, legends and all original values. Add `--update-previews` to copy the PNGs into `docs/assets/examples/references/` for the README. Outputs are separate:

- Styled: `build/reference-gallery/figures4papers-minimal/`
- Minimal: `build/reference-gallery/minimal/figures4papers-minimal/`

Inside either root:

- Native PDF/PNG/SVG and a `.layout.json` per figure: `reference-review/figures/`
- One-figure-per-page PDF: `gallery.pdf` (also `reference-review/reference-figures.pdf`)
- Gallery: `gallery.html`; manifest: `gallery-manifest.json`
- Article proof: `article-context/all-16-figures-in-article-context.pdf` and `article-context/article-context.html`
- Data, sources and checks: `reference-review/data-and-sources.json`, `reference-review/validation.json`
- Source archive: `reference-review/reference-figures-source.zip`

## What changed from R1

- White plot areas on the `#EEF3F8` figure block, a single baseline and solid value-axis grid, the R2 type hierarchy and R2 colours (at most six categories; otherwise cobalt emphasis against gray).
- Direct end labels where they fit (U3, T1, T3, H1–H4, M4 end values); legends above the chart otherwise (U2, P1, P2, M2, M3).
- Emphasis references (H1–H4, T3) are solid labelled gray lines instead of dashed ones.
- **M1** is now lollipop small multiples: ImmunoStruct in cobalt, the other eight methods in gray, method names shared on the left, supplied standard deviations drawn as lines.
- **M2** is 4 prompts × 2 tasks (still eight panels) with horizontal stacks, so full model names label the bars. Four colours encode the brute-force categories (gray for "neither"), instead of seven model colours plus hatching.
- **M3** stacks its two panels (2 × 1) so both use the full text width.
- **P1** keeps the original benchmark-specific radial scales (POPE 75–91, MathVista 30–61, MMBench 40–85), which the notes state. This is a deliberate exception to R2's common-scale radar rule, made to preserve the original axis scales.
- Width: every figure is 6.75 inches wide, the library's hard limit.

## Checks

Each build asserts that plotted values equal the source arrays (and that error bars span the supplied deviations), that all text lies inside the figure without overlaps, that surfaces and frames follow R2, that panel counts match the originals (27 panels in total), and that PDFs embed fonts in the R2 point sizes. The gallery check also confirms that no SVG contains an R1 surface colour. None of the checks depends on exact figure heights, which vary with installed fonts and the Matplotlib version.

## Layout

`render.py` prepares a disposable workspace under `build/` from versioned sources: the scripts in `scripts/`, the inputs in `examples/data/inputs/`, the upstream code in `third_party/figures4papers/` and a copy of the live settings. Use the runner rather than invoking the scripts from their tracked directory.

| Script | Purpose |
|---|---|
| `scripts/common.py` | Settings, inputs, export and validation shared by all renderers |
| `scripts/render_urban_samples.py` | U1–U3 from the Urban Institute workbook |
| `scripts/render_multipanel_examples.py` | M1–M4 |
| `scripts/render_reference_collection.py` | T1–T3, H1–H4, P1–P2; renders all 16 and the combined PDF |
| `scripts/render_article_context.py` | Lorem ipsum article proof (PDF and HTML) |
| `scripts/build_gallery.py` | Gallery page, manifest and source archive |

`r1-selected-style.json` is kept only as the record of the R1 settings; no script reads it.
