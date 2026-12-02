# Reusable plotting starters

**New plots do not need to be rebuilt from scratch.** Copy the nearest starter, replace its data and captions, and run it. The shared [plotting_resources](../src/plotting_resources/) module reads the approved [selected_style.json](../src/plotting_resources/selected_style.json) and handles the styling, figure layout and exports.

[Example gallery](../build/templates/gallery.html) · [Example PDF](../build/templates/template-examples.pdf) · [Portable starter kit](../build/templates/plotting-template-starter-kit.zip)

## Quick start

From the repository root:

```sh
python -m pip install -e '.[examples]'
cp templates/line_plot.py templates/my_plot.py
# Edit the data, axis labels, title, subtitle, source and notes in my_plot.py.
python templates/my_plot.py
```

This creates `my_plot.pdf`, `my_plot.png` and `my_plot.svg` in `build/templates/`, plus a small layout report. The script name determines the output name. Keep a copied starter beside `_common.py`, or import the installed `plotting_resources` package directly in your own script. The starter ZIP contains the package, settings, dependencies and editable examples; extract it and install with `pip install -e '.[examples]'`.

Add `--minimal` to any command to remove the title, subtitle, source and notes and use white figure and plot backgrounds. Axis/panel labels, legends, colors, fonts and marks remain. Minimal output is saved separately under `build/templates/minimal/`. With direct library use, call `plots.export(f, path, minimal=True, ...)`.

**Install Arial Regular, Bold and Italic for final exports.** Without them, the library uses Liberation Sans or Arimo, which have identical glyph widths, and prints a warning. Fonts are embedded in PDFs.

## Pick a starter

| File | Use it for | Inputs you replace |
|---|---|---|
| [line_plot.py](line_plot.py) | Several categorical line series, with optional uncertainty bands and end labels | X values; named Y arrays; optional spreads |
| [emphasis_lines.py](emphasis_lines.py) | One cobalt series against labelled gray baselines | X values; focus array; named comparisons |
| [horizontal_bars.py](horizontal_bars.py) | Ranked bars, optional errors, one highlighted entry | Category labels; values; errors; highlighted index |
| [grouped_bars.py](grouped_bars.py) | Several methods per category | Categories; named value/error arrays |
| [stacked_bars.py](stacked_bars.py) | Composition or probability stacks; ordered components use a light-to-dark scale | Categories; named component arrays; `ORDERED` |
| [area_plot.py](area_plot.py) | Publication trends or cumulative series, with an optional annotated event | X values; named cumulative arrays; event |
| [multi_panel.py](multi_panel.py) | A shared-scale panel grid | Row/column count; one dataset per panel |
| [scatter_plot.py](scatter_plot.py) | Grouped points with a y = x reference | Named (x, y) arrays |
| [heatmap.py](heatmap.py) | Correlation or other matrices; diverging scale for signed values | Matrix; row/column labels |
| [distribution.py](distribution.py) | Replicate values per group with box summaries | Named arrays of observations; reference level |
| [dot_plot.py](dot_plot.py) | Several series across dimensions on one shared axis | Dimension names; named score arrays |
| [radar_plot.py](radar_plot.py) | Profiles measured on one common scale (prefer dot_plot.py) | Dimension names; named score arrays; limits |
| [custom_panels.py](custom_panels.py) | Diagrams, equations, scatter plots or mixed panels | Ordinary Matplotlib drawing commands inside each panel |

Every starter has clearly named `TITLE`, `SUBTITLE`, `SOURCE` and `NOTES` fields. The samples are synthetic; replace their source and uncertainty descriptions when using real results. For vertical single-series bars, copy `horizontal_bars.py`, use `horizontal=False`, and put the value-axis label on the y axis.

## What is automatic

- **Typography:** an Arial hierarchy. Bold 11 pt title, 9.5 pt subtitle, regular 9 pt axis titles, 8.5 pt tick labels, 7.5 pt source and notes, and bold 11 pt panel letters.
- **Colour:** the R2 palette, with text-safe label variants and sequential and diverging scales for matrices. White plot areas sit on a `#EEF3F8` figure block.
- **Structure:** no box frame, a solid hairline grid and a dark baseline.
- **Y-axis titles** are moved above the axis, horizontally, when the figure is finished. Panels with titles keep a rotated y-axis title.
- **Labels and legends:** `end_labels()` labels series directly, spacing the labels so they don't overlap. Otherwise a shared legend sits above the chart, with duplicate entries removed and fewer columns if the labels are too wide.
- **Layout:** headings and footnotes wrap, label margins are measured, and the top and bottom padding are an equal 13.5 pt. The canvas fits the content without shrinking the text.
- **Exports:** native-size vector PDFs, 300 dpi PNGs and SVGs. SVGs containing math use outlined text to preserve glyphs on other systems.

The native chart defaults are 6.25 inches wide with a 2.2-inch-high axes region; multi-panel charts also default to 6.25 inches wide, with 1.65-inch-high panels. The complete exported figure adds 18 pt of padding on each side, making its default total width 6.75 inches, matching the article text column. 6.75 inches is a hard limit: `ps.figure()` refuses a wider `width`, and `finish()` refuses a figure widened afterwards. When content does not fit, rearrange panels or shorten labels; pass a narrower `width` for narrower columns. These are reusable starting proportions close to the approved compact examples. The prior 75% comparison was relative to specific old figures, not a universal percentage to apply to new datasets. Figure height grows as needed for labels, legends and notes. Override `width` or `panel_height` in `ps.figure(...)` when the content needs more space; text and strokes remain the same physical size.

## Data from a CSV

The arrays in a starter can be loaded instead of typed. For example, replace the `X`/`DATA` definitions in the line starter with:

```python
import csv
from pathlib import Path

with (Path(__file__).parent / "my_data.csv").open(newline="") as file:
    rows = list(csv.DictReader(file))
X = [float(row["step"]) for row in rows]
DATA = {
    "Method A": [float(row["method_a"]) for row in rows],
    "Method B": [float(row["method_b"]) for row in rows],
}
```

Units, appropriate axis limits, the meaning of error bars, statistical calculations and any custom scientific geometry remain your choices. Helpers do not silently normalize data, infer significance or invent uncertainty. Very long labels, unusually many categories, overlapping annotations or dense custom drawings still need a visual review. Use explicit category-to-color mappings for related figures rather than changing category order between them.

## Rebuild and inspect every starter

```sh
python templates/render_all.py
```

This runs all thirteen starters, checks embedded fonts, sizes and text bounds in their PDFs, and produces a combined PDF, HTML gallery and portable ZIP. It does not regenerate the reference gallery. Set `PAPER_OUTPUT_DIR` to write exports elsewhere.

## Existing scripts are still useful

| Existing file | Purpose |
|---|---|
| `render_reference_collection.py` | Rebuild all 16 specific reference examples from their saved data |
| `render_multipanel_examples.py` | Rebuild the four original repository multi-panel examples, including the custom concept illustration |
| `render_article_context.py` | Put those saved figures into lorem ipsum article pages |
| `build_gallery.py` | Assemble their downloadable gallery, combined PDF and source archive |
| `render_*study.py`, `render_*options.py`, `render_*sweep.py` | Preserve earlier palette, background and typography explorations |

Use these starters for new data. The reference-gallery renderers draw their figures with the same library and settings. `minimal_theme.py` is the old beige/Helvetica theme and is not the current default.
