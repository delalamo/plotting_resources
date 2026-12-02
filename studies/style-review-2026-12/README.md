# Style review, December 2026: critique of R1 and a proposed R2

This review covers the selected style: R1 palette, S3 structure, option-A blue backgrounds and 10 pt Arial (`src/plotting_resources`, `docs/style-guide.md`). It offers concrete revisions and shows each one side by side with the current implementation on the same synthetic data.

- **Left** of every comparison: drawn by the unmodified `plotting_resources` package.
- **Right**: drawn by [`proposed_style.py`](proposed_style.py). That module reuses the library's measured `finish()` layout and changes only tokens and mark treatments.
- Regenerate with `python studies/style-review-2026-12/render_comparisons.py`; it also needs `pip install colorspacious`.
- If Arial is missing, the script uses Liberation Sans, which has the same glyph widths, under the name Arial.

**Status: adopted.** These recommendations became the R2 default on 2 December 2026; see [docs/style-guide.md](../../docs/style-guide.md).
- The comparison images record the R1 library before that change.
- `render_comparisons.py` and `proposed_style.py` reproduce them only against the R1 library at commit `c47f12e`. Run `git checkout c47f12e` first.
- Each recommendation below stands on its own, so you can adopt them individually.

---

## What already works

Credit first: several decisions in this repository are better than most plotting styles.

- **Physical sizing.** Fonts are specified at the final printed size and never scaled down, and the default width matches the text column. Most scientific figures fail exactly here.
- **Measured layout.** `finish()` measures real text bounds for titles, legends and footers, which prevents the usual collisions and dead space.
- **Data integrity.** Bars start at zero, totals are never renormalized silently, and raw arrays are preserved and documented.
- **Fixed category-to-colour mappings** stay the same across related figures.
- **Emphasis treatment** (one blue series against grays) is the right idea.
- **Minimal mode** produces a journal-ready white version from the same code.

The critique below concerns how these good foundations *look*, not whether they are rigorous.

---

## 1. Backgrounds and frame: the biggest single improvement

![Line chart comparison](comparisons/01-lines.png)

**Issues**

1. **The plot area is tinted the same hue as the lead data colour.** Cobalt sits on pale blue (`#D8E8F4`), so the series the reader should notice first gets the least separation from the background. Every palette colour loses about 20% of its contrast on this panel. Old gold drops to **2.8:1**, below the 3:1 WCAG guideline for graphical objects.
2. **Transparent fills turn muddy.** Bands, area fills and radar fills are alpha-blended onto blue, so brick at 14% opacity reads as mauve and gold reads as khaki. Readers cannot match a fill to its line colour. See the area and radar comparisons below.
3. **Two stacked tints plus a four-sided slate frame plus a dotted xy grid** make four layers of non-data ink before any data is drawn. Dotted 0.45 pt gridlines also shimmer at screen resolution and can drop out in print.
4. **Print and journal fit.** Most journals reproduce figures on white. The styled output then becomes a blue rectangle on a white page, while minimal mode drops the tint entirely. That is effectively two different styles.

**Proposal**

- **Keep the blue identity, but move it outward.** Tint only the outer figure block (`#EEF3F8`) and make the plot area **white**. The white plot area reads as a card, so no frame is needed. Minimal mode stays as it is.
- **Remove the box frame and the dotted grids.** Use one **solid hairline y-grid** (`#E1E5E9`, 0.6 pt) and a dark **0.8 pt baseline** on the x-axis.
  - Drop y tick marks: the grid already does that job.
  - Add an x grid only where the reader needs to read x values, for example in scatter plots.

## 2. Typography: build a hierarchy

**Issues**

1. **Everything is 10 pt**: title, subtitle, axis titles, tick labels, legend, direct labels. With nothing to rank them, the eye has no entry point, and tick labels shout as loudly as the title.
2. **Bold axis titles compete with the figure title.** The rotated bold "Score" is the second-heaviest text in every chart.
3. **Rotated y-axis titles** cost a column of width and must be read sideways.
4. **Subtitles in full ink** look like a second title. In the scatter example, a 10 pt subtitle wraps onto a second line holding a lone "x".
5. **Hard dependency on Arial** with no fallback. `apply_theme()` raises if Arial is missing, so rendering on Linux or in CI fails unless fonts are installed by hand.

**Proposal**

| Role | R1 | Proposed |
|---|---|---|
| Figure title | 10 pt bold | **11 pt bold**, `#1F2328` |
| Subtitle | 10 pt regular, ink | **9.5 pt regular, `#52595F`** |
| Axis titles | 10 pt **bold**, rotated | **9 pt regular, `#52595F`, horizontal above the axis** |
| Tick labels | 10 pt ink | **8.5 pt, `#52595F`** |
| Legend / direct labels | 10 pt | 9 pt; direct labels in a darker text-safe version of the series colour |
| Panel letters | 10 pt **regular** | **11 pt bold**, the Nature/Cell convention |
| Source and notes | 8 pt | 7.5 pt `#6B7177`, notes directly under the source |

- 7.5–8.5 pt at final size is well above journal minimums (usually 5–7 pt).
- **Font:** keep Arial, since many journals require it. In `apply_theme()`, fall back to the metric-compatible **Liberation Sans**, or Helvetica, and print a warning rather than raising.
  - If you ever want a more distinctive house face, **Inter** or **Source Sans 3** have tabular figures and open licences. That is optional.

## 3. Palette

![Palette comparison](comparisons/00-palette.png)

**Issues**, measured in CAM02-UCS with full-severity colour-vision-deficiency (CVD) simulation:

1. **The six main colours sit in a narrow lightness band** (J = 40–60), so they are hard to separate in grayscale and for colour-blind readers.
2. **Weakest pairs:**
   - Cobalt and violet slate: ΔE **6.5** under protanopia.
   - Malachite and heather rose: ΔE **7.8** under deuteranopia.
   - Brick and gold both turn olive under deuteranopia (ΔE 12.7).
   - About 10–12 is a comfortable minimum.
3. **The neutral "extended" colours** (supporting gray, brown, olive) are muddier versions of the main colours. A 9-colour categorical set is already past what readers can tell apart.
4. **Comparison grays on blue:** `#B7B7B7` is **1.6:1** against the plot background, nearly invisible as a thin dashed line.
5. **No sequential or diverging scales.** The style guide says so explicitly. As a result, a heatmap made with the library falls back to Matplotlib's viridis, which has nothing to do with the house palette (see §7).

**Proposed R2 palette.** It keeps the cobalt/brick/gold identity but spreads the colours across lightness levels:

| | Cobalt | Brick | Saffron | Teal | Orchid | Sky |
|---|---|---|---|---|---|---|
| Fill / line | `#1D5591` | `#C8463A` | `#DDA52A` | `#2A8C7D` | `#C77CAB` | `#7FB1DC` |
| Text-safe label (≥ 4.5:1 on white) | `#1D5591` | `#C8463A` | `#946D18` | `#288476` | `#B55190` | `#327AB8` |

- Minimum pairwise ΔE across normal vision, deuteranopia, protanopia and tritanopia rises from **6.5 to 11.0**.
- The grayscale lightness of cobalt, brick and saffron is now clearly distinct: dark, middle and light.
- **Trade-off, stated plainly:** saffron and sky are light (2.2–2.3:1 on white).
  - They work well as fills, bars and thick lines.
  - For thin lines, use the first four colours.
  - Always draw text in the text-safe column. `proposed_style.text_safe()` derives these automatically.
- **Cap categorical use at six.** Beyond that, group categories or use emphasis (one colour plus gray).
- **Add two continuous scales:** sequential `r2_cobalt` (light to dark cobalt) and diverging `r2_brick_cobalt` (brick, warm white, cobalt).

## 4. Legends and labels

![Emphasis comparison](comparisons/02-emphasis.png)

**Issues**

1. **The legend below the plot is the last thing read but the first thing needed.** The eye must travel from a line, down past the axis title, to the key and back.
2. **Five dash patterns × five grays** in the emphasis template need a six-entry legend to decode. In practice the grays and dashes are not distinguishable; the guide admits as much.
3. **Line-plus-marker legend handles are long**, so the legend grows wide.

**Proposal**

- **Label lines directly** at their right end. `end_labels()` spaces labels vertically so they never overlap and colours them with the text-safe palette. The style guide already does this for T1 and T3; make it the default for 2–6 series.
- **Emphasis charts:**
  - Draw references as *solid*, thinner (1.1 pt) lines in a single context gray `#B4BBC2`, labelled in a darker gray.
  - Draw the focus at 2.4 pt with dot markers, and label it in bold.
  - The reader no longer needs to decode dashes.
- **Where a legend is still needed** (bars, scatter), put it **above** the plot area, aligned with the chart, or inside an empty corner.

## 5. Bars

![Grouped bars](comparisons/03-grouped-bars.png)
![Ranked bars](comparisons/04-ranked-bars.png)

**Issues**

1. **A dark 0.35 pt outline on every bar** adds visual weight, and adjacent grouped bars touch, so they merge into a block.
2. **Ranked bars:** the gray `#979797` on blue looks dirty. The x-axis 0.0–1.0 duplicates the value labels. The highlighted category is not emphasised in its label.

**Proposal**

- **Separate bars with white gaps instead of dark outlines:** a 1.2 pt panel-coloured edge.
- **Error bars:** 0.8 pt in `#3A3F44`.
- **Ranked bars:**
  - Use a light context gray for the others.
  - Drop the redundant x-axis when every bar carries a value label.
  - Make the focus row's label and value bold and coloured.

## 6. Composition (stacked bars)

![Stacked bars](comparisons/05-stacked.png)

**Issues**

1. **The outcome categories are ordered** (none → complete), but categorical hues hide that order.
2. **Components after the first are drawn at 80% opacity**, mixing them with the blue background.
3. **The legend reads left to right** while the stack reads bottom to top, so the reader has to work out the mapping.
4. **0.0–1.0 proportions** where percentages are natural.

**Proposal**

- **Ordered categories:** use a one-hue sequential ramp. Use categorical colours only for unordered parts.
- **Direct labels** sit beside the last bar, in stack order.
- **Show segment percentages** inside the segments, in white or ink depending on segment lightness.
- **Use percentage ticks.**

## 7. Charts the library does not yet cover

The library has no helper for scatter plots, heatmaps or distributions. The left-hand images show what a user of the current templates gets: the R1 theme plus Matplotlib defaults.

![Scatter](comparisons/06-scatter.png)
![Heatmap](comparisons/07-heatmap.png)
![Distribution](comparisons/08-distribution.png)

**Scatter.** Use marker *shapes* as well as colour, 80% opacity with a thin white edge to show overplotting, a gray y = x reference line, and a legend inside an empty corner.

**Heatmap.** Use the diverging house scale centred at 0. Show only the lower triangle, so each value appears once. Add white cell gaps, value annotations whose text colour switches on dark cells, and a frameless colour bar. Add `heatmap()` and `correlation()` helpers so nobody falls back to viridis.

**Distributions.** Show every replicate as a jittered point beneath a hollow box with a heavy median. Hide outlier markers, since the points already show them. Draw a dashed reference line at the control level. The default Matplotlib box plot (red medians, black whiskers) clashes with the style and hides n.

## 8. Multi-panel figures

![Small multiples](comparisons/09-small-multiples.png)

**Issues**

1. **Five categorical colours** where the message is "ours vs everyone else", and the key is detached below the panels.
2. **Panel letters are regular weight** next to bold titles, so they disappear.
3. **The reader must compare bar heights** with no values shown, across panels whose x-axes carry no labels.

**Proposal**

- **Lollipop (dot) charts with shared method labels on the left:**
  - Cobalt for the method of interest, gray for the rest.
  - Values printed at each dot.
- **Bold 11 pt panel letters.**
- The same structure also fixes the dense M1 (IEDB) layout in the reference gallery. Its 9-colour legend is currently spread across three columns that do not line up with the panels.

## 9. Areas

![Area](comparisons/10-area.png)

**Issues**

- **Overlapping alpha fills on blue** produce a single mauve-gray mass.
- **The story** (application papers overtook methods papers in 2023) is not marked.

**Proposal**

- **Light 10% fills on white**, which keep their hue.
- **Direct labels**, plus a light annotation marking the crossover.

## 10. Radar charts

![Radar](comparisons/11-radar.png)

**Issues**

- **A rectangular framed panel behind a circular chart.**
- **Radial tick labels** (25/50/75/100) sit on the first spoke, where they collide with the data.
- **Filled polygons** blend into gray-blue.

**Proposal**

- **If a radar is required:**
  - Drop the box and use a white disc with solid hairline rings.
  - Move the radial labels into the gap between the first two spokes and make them smaller and lighter.
  - Use 7% fills and 1.75 pt lines.
- **Better still, use a dot plot.** Values are read off one shared linear axis, the order of dimensions no longer changes the shape, and the range bar shows the spread. Radar polygon areas are not comparable quantities.

## 11. Spacing and geometry

- **Remove the 0.65 in left margin.** With horizontal axis titles, it was only needed for the rotated label.
- **Tighten the label-to-footer gaps:**
  - Source and notes form one block (2 pt between them).
  - The chart-to-source gap is 10 pt.
  - The subtitle-to-chart gap is 11 pt, so the y-axis title has room.
- **Keep the 6.25/6.75 in widths and native-size policy unchanged.** They are correct.
- Bar width 0.7 for single-series and stacked bars with few categories looks heavy; 0.6–0.65 reads lighter.

## 12. Code and configuration

These are not visual, but they make the style harder to keep consistent:

- **`selected_style.json` mixes several things:**
  - Tokens.
  - Decision history (`background_revision`, `height_revision`, …).
  - Paper-specific category mappings (`DPO`, `ImmunoStruct`, `DeepSeek…`).
  - Duplicated values: `style.theme` repeats `style`.
  - Suggested fix: split it into `tokens.json` (what the code reads), `decisions/` (history) and per-project mapping files.
- **Dense one-line code** in `charts.py` and `layout.py`, for example `left,right,bottom,top=.65,.18,.55,.30`. It is hard to review and hard to copy from, which matters for a repository whose purpose is to be copied.
  - Running `ruff format` once would help.
  - Named constants for the magic numbers would help more.
- **No helpers** for scatter, heatmap, distribution or dot plots (§7). Users will improvise and drift from the style.
- **`theme.apply_theme()` changes global `rcParams`** and never restores them. Mixing styles in one process leaks settings; this review had to reset them between renders.
  - Offer `with plots.style():` as a context manager.

---

## Suggested adoption order

| Priority | Change | Effort |
|---|---|---|
| 1 | White plot area; tint only the outer block; drop box frame and dotted grid | Token change plus `style_axes()` |
| 2 | Typographic hierarchy, horizontal y-axis titles, bold panel letters | Token change plus one helper |
| 3 | Direct labels by default; solid-gray emphasis treatment | `end_labels()` helper |
| 4 | R2 palette with text-safe variants; sequential and diverging scales | Token change; re-check fixed mappings |
| 5 | White-gap bars and stacked-bar treatment | `charts.py` |
| 6 | Scatter, heatmap, distribution and dot-plot helpers | New helpers |
| 7 | Config split, Arial fallback, rcParams context manager | Refactor |

Priorities 1–3 alone account for most of the visible improvement and do not require re-approving the palette.
