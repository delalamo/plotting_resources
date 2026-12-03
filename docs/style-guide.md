# Plotting style guide: R2

**Adopted on 2 December 2026**, superseding R1. The rationale, measurements and side-by-side comparisons are in the [December 2026 style review](../studies/style-review-2026-12/README.md). [selected_style.json](../src/plotting_resources/selected_style.json) holds the machine-readable settings, and [plotting_resources](../src/plotting_resources/) applies them. For a new figure, start from a [template](../templates/README.md).

In one paragraph: data sit on a **white plot area**, and the pale-blue identity moves to the outer figure block. There is **no box frame and no dotted grid**: one solid hairline y-grid and a dark baseline. Text follows an **Arial hierarchy** from an 11 pt title down to 7.5 pt sources and notes. The **R2 palette** keeps cobalt, brick and gold but spreads them across lightness levels. Series are **labelled directly** wherever possible, and legends sit above the chart.

![Line starter](assets/examples/templates/styled/line_plot.png)

## 1. Surfaces and structure

| Element | Setting |
|---|---|
| Plot area, inside axes | **White `#FFFFFF`** |
| Figure block (titles, labels, legend, footer, padding) | Pale blue **`#EEF3F8`**; the white plot area reads as a card on it |
| Minimal mode | Both surfaces white; title, subtitle, source and notes removed |
| Frame | None. A **0.8 pt `#3A3F44` baseline** on the x-axis only; on horizontal bar charts, the baseline is the zero line at the left |
| Grid | Solid **0.6 pt `#E1E5E9`** hairlines on the value axis (y by default); add x gridlines only where readers read x values, as in scatter plots |
| Ticks | No y ticks (the grid does that job); 3 pt x ticks where there is a baseline |
| Text colours | Primary `#1F2328` (titles, direct labels); secondary `#52595F` (subtitle, axis titles, tick labels); tertiary `#6B7177` (source, notes) |

## 2. Typography

| Role | Size | Weight / colour |
|---|---|---|
| Figure title | **11 pt** | Bold, primary |
| Subtitle | 9.5 pt | Regular, secondary |
| Axis titles | 9 pt | Regular, secondary; **the y-axis title sits horizontally above the tick labels** |
| Tick labels | 8.5 pt | Regular, secondary |
| Legend, direct labels, value labels | 9 pt | Regular; direct labels in the series' text-safe colour |
| Small annotations, in-segment values | 8 pt | Regular |
| Panel titles | 9.5 pt | Bold, primary |
| Panel letters | **11 pt** | **Bold**, lowercase in reading order (a, b, c…) |
| Source and notes | 7.5 pt | Regular, tertiary; notes follow the source with a 2 pt gap |

- **Font.** Arial is preferred. If Arial is missing, the library falls back to a font with identical glyph widths (Liberation Sans or Arimo, which share Arial's metrics) and warns you, so layouts don't change. Install Arial for final exports. PDFs embed TrueType fonts.
- **Final size.** Sizes apply at the final physical size. Regenerate a figure at the size it will be printed; never shrink an export.
- **Rotated y-axis titles.** The y-axis title stays rotated beside the axis when the panel has a title, because it would otherwise collide with that title. Call `rotated_ylabel(ax)` to keep it rotated anywhere else.
- **Math.** Use Matplotlib mathtext: Arial for letters and STIX only for symbols Arial lacks.

## 3. Colour

### Categorical palette

| | Cobalt | Brick | Saffron | Teal | Orchid | Sky |
|---|---|---|---|---|---|---|
| Fill / line | `#1D5591` | `#C8463A` | `#DDA52A` | `#2A8C7D` | `#C77CAB` | `#7FB1DC` |
| Text-safe label | `#1D5591` | `#C8463A` | `#946D18` | `#288476` | `#B55190` | `#327AB8` |

- **Six categories at most.** Beyond six, group categories or use the emphasis treatment; the library raises an error otherwise.
- **Text uses the text-safe row** (at least 4.5:1 contrast on white). `text_safe()` derives it for any colour.
- **Saffron and sky are light** (about 2.2:1 on white). Use them for fills, bars and thick lines, and prefer the first four colours for thin lines.
- **Colour-blind readers.** The worst-case separation between any two colours (ΔE, CAM02-UCS) is 11.0 under simulated deuteranopia, protanopia and tritanopia. R1's worst case was 6.5. Marker shapes add redundancy in scatter and dot plots.
- **Keep colour assignments stable.** Map each category to the same colour across related figures. Paper-specific mappings belong with the paper, not in the library settings.

### Continuous scales

| Scale | Use | Stops |
|---|---|---|
| `r2_sequential` | Magnitudes, ordered categories | `#F2F6FB` → `#1D5591` → `#0E2F55` |
| `r2_diverging` | Signed values; centred on zero | `#8E2A22` brick → `#F6F4F2` → `#163F6E` cobalt |

`heatmap()` chooses the diverging scale automatically when the data have both signs. `stacked_bars(..., ordered=True)` samples the sequential scale.

### Emphasis

- **The focus series:** cobalt, **2.4 pt**, with dot markers, drawn last, labelled in bold.
- **References:** solid **1.1 pt `#B4BBC2`** lines, labelled at their ends in `#8D959C`.
- **No dash patterns.** The labels identify each reference.
- **Ranked bars and lollipops** use the same treatment: cobalt focus against gray, with the focus row's label and value in bold.

## 4. Marks

| Mark | Setting |
|---|---|
| Lines | 1.75 pt, round caps; markers optional, **filled** at 4.2 pt with a 0.9 pt white halo |
| Uncertainty bands | Series colour, 16% opacity |
| Area fills | Series colour, 10% opacity, on white so the hue stays true |
| Bars | Width 0.7; **no outline**. Grouped bars fill 0.8 of the category, separated by 1.2 pt white gaps |
| Stacked bars | 1 pt white separators; fully opaque; components labelled to the right of the plot, level with the last bar |
| Error bars | 0.8 pt `#3A3F44`, 2.5 pt caps (no caps on horizontal bars) |
| Scatter | 18 pt² markers, 80% opacity, 0.5 pt white edge; colour **and** shape per group |
| Distributions | Every observation jittered beneath a hollow box (1 pt) with a 2 pt median; whiskers at 1.5 × IQR |
| Heatmaps | 1.5 pt white cell gaps; values printed in white or ink, whichever contrasts more; frameless colour bar; lower triangle only for symmetric matrices |
| Reference lines | 0.8 pt dashed `#8D959C` |
| Radar | White disc, solid hairline rings, ring labels between the first two spokes, 7% fills. Prefer a dot plot |

## 5. Labels and legends

1. **Label series directly** (`end_labels()`) for two to six lines or areas. Labels are placed when the figure is finished:
   - **On the figure block, never straddling the plot.** Each label starts 6 pt to the right of the white plot area, level with its series' last value. The usual 18 pt outer padding follows it.
   - **Wrapped when long.** Labels wider than 90 pt (a fifth of the native chart width) wrap at word boundaries.
   - **Spaced by measured height** (at least 11.5 pt between centres), so wrapped labels never overlap.
2. **Where a legend is needed** (grouped bars, scatter, radar), it sits **above the chart**, left-aligned, between the subtitle and the plot. Pass `legend_position='below'` to place it under the axis labels instead. Inside an empty corner is also fine for scatter plots.
3. Directly labelled series are left out of the shared legend automatically.
4. **When every bar carries a value label**, drop the numeric axis (`value_axis=False`).
5. **Titles state the finding** ("Method A leads on every dataset"); subtitles state the measure, units and uncertainty.

## 6. Layout and spacing

| Relationship | Setting |
|---|---|
| Native chart width | 6.25 in; complete figure 6.75 in (486 pt), matching the text column. **6.75 in is a hard maximum**: `figure()` and `finish()` raise an error for anything wider. Rearrange panels rather than widen |
| Default axes height | 2.2 in single panel; 1.65 in per panel in grids |
| Outer padding | 18 pt left and right; 13.5 pt top and bottom |
| Title to subtitle | 2 pt |
| Subtitle to chart content | 11 pt |
| Top legend to chart | 6 pt |
| Plot edge to end labels | 6 pt; labels wrap beyond 90 pt |
| Y-axis title above axis | 5 pt |
| Chart to source | 10 pt; source to notes 2 pt |
| Panel gaps | 0.25 in with a shared y-axis; 0.6 in otherwise; 0.615 in between rows |

`finish()` measures every text element. It widens label margins without shrinking text or axes heights, and trims the canvas to equal top and bottom padding.

**Why 6.75 in.** It is the full text width of two-column ML templates such as ICML (6.75 in, two 3.25 in columns with a 0.25 in gap), so a full-width figure is placed at 100% and its type sizes hold. Single-column templates are narrower: NeurIPS, ICLR and COLM use 5.5 in, where a 6.75 in figure would be scaled to about 81% (8.5 pt ticks become about 6.9 pt). For those venues, or a single two-column column, pass a smaller `width` to `figure()` rather than scaling the export. When content does not fit, rearrange panels (as the reference gallery does for M2 and M3) instead of widening.

## 7. Multi-panel figures

- Order panels left to right, then top to bottom, with **bold lowercase panel letters**.
- Comparable panels share dimensions, axis limits and category colours. Interior tick labels are suppressed.
- Use one shared legend, or direct labels, for shared encodings.
- For "ours versus the rest" across several metrics, prefer `lollipop()` small multiples with method names shared on the left.

## 8. Data integrity

These rules are unchanged from R1:

- Bars start at zero.
- Supplied values and uncertainties are never renormalised, smoothed or rescaled. `stacked_bars()` preserves source totals such as 0.999.
- Radar charts use one common scale.
- Synthetic examples are labelled as synthetic.
- Selecting a focus series does not imply it is the best performer.

## 9. Exports

| Output | Setting |
|---|---|
| PDF | Vector, embedded TrueType fonts |
| PNG | 300 dpi |
| SVG | Editable text; outlined glyphs when math is present |
| Layout report | `<name>.layout.json` beside each export |

`export()` fails if any text falls outside the figure.

## 10. Library quick reference

| Helper | Purpose |
|---|---|
| `figure()` | Native-size figure and styled axes |
| `finish()`, `export()` | Measured layout; PDF/PNG/SVG |
| `style()` | Context manager: apply the theme and restore the previous settings afterwards |
| `line()`, `band()`, `area()`, `end_labels()` | Lines, uncertainty bands, filled areas, end labels |
| `emphasis_lines()` | Cobalt focus against gray references |
| `bars()`, `grouped_bars()`, `stacked_bars()`, `lollipop()` | Bar-family charts |
| `scatter()`, `distribution()`, `heatmap()`, `dot_plot()` | Points, distributions, matrices, multi-series comparisons |
| `radar()` | Common-scale radar (prefer `dot_plot()`) |
| `panel_title()`, `rotated_ylabel()`, `reference_line()` | Panel headings, y-axis title placement, reference lines |
| `text_safe()`, `contrast()` | Colour utilities |

## 11. History

R2 replaces the following R1 settings:

- The `#D8E8F4` plot / `#EDF4F9` figure backgrounds.
- The four-sided slate frame and dotted xy grid.
- Uniform 10 pt type with bold axis titles.
- The nine-colour R1 palette.
- Legends below the chart.
- Dashed gray emphasis references.

The [16-figure reference gallery](../examples/reference_gallery/README.md) was reviewed in R1 and re-rendered in R2 on 2 December 2026; it renders from the live settings. The R1 settings are kept in [r1-selected-style.json](../examples/reference_gallery/r1-selected-style.json) for the record, and the R1 renderings are in the Git history. The R1 guide is preserved in the Git history (`docs/style-guide.md` before 2 December 2026); earlier studies are under [studies](../studies/README.md).

Original example code and data: [Chen Liu, figures4papers](https://github.com/ChenLiu-1996/figures4papers), under [CC BY-NC 4.0](../third_party/figures4papers/LICENSE).
