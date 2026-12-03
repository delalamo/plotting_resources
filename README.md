# Plotting resources

**Original inspiration: [Chen Liu’s figures4papers](https://github.com/ChenLiu-1996/figures4papers).** This project began by adapting its scientific plotting examples; the retained repository figures and several reference variants below derive from that code and data. We then developed our own typography, palette, layouts and reusable templates. Upstream material retains its [CC BY-NC 4.0 license](third_party/figures4papers/LICENSE); see [provenance and licenses](third_party/README.md).

Reusable scientific plotting templates, a complete style guide, and reproducible examples.
The selected style is **R2** (adopted 2 December 2026):
- **White plot areas** on a pale-blue **#EEF3F8** figure block, with no box frame and a solid hairline grid.
- An **Arial type hierarchy**: 11 pt bold title, 9.5 pt subtitle, 9 pt axis titles placed horizontally above the axis, 8.5 pt ticks, 7.5 pt source and notes.
- The **R2 cobalt/brick/saffron palette**, chosen so the colours stay distinguishable for colour-blind readers.
- Series are **labelled directly**; where a legend is needed, it sits above the chart.

Complete figures are **at most 6.75 inches** wide (a hard limit: the ICML/CVPR two-column text width), so they are never scaled down when placed. The [December 2026 style review](studies/style-review-2026-12/README.md) explains each change with side-by-side comparisons.

- **[Browse all example plots](docs/examples.md)**: every reference figure and template, styled and minimal side by side.
- [Style guide](docs/style-guide.md): exact colors, typography, marks, dimensions and spacing.
- [Editable starters](templates/README.md): thirteen scripts for common plot types; replace data and captions.
- [Setup](docs/setup.md) and [adopted decisions](docs/decisions.md).
- [Reference gallery](examples/reference_gallery/README.md): 16 reference figures from real and synthetic data, with lorem ipsum article proofs, rendered in R2.
- [Design history](studies/README.md): research, earlier studies and decision records.

![Selected line style](docs/assets/line_plot.png)

## All examples

**[Browse every example as images, styled and minimal side by side →](docs/examples.md)**

Every example has a **styled** preview and a **minimal** preview on white. Minimal mode removes figure titles, subtitles, sources and notes while retaining axis/panel labels and legends. These previews are saved in the repository so the links work on GitHub; the scripts regenerate PDF, PNG and SVG exports.

### Reference figures

These 16 figures were first reviewed in the R1 style and were re-rendered in R2 on 2 December 2026 with the `plotting_resources` helpers. Every original data array, supplied uncertainty, axis scale and panel count is preserved; the renderers assert the plotted values against the source data. The styled previews are complete figures (title, subtitle, source and notes); minimal previews omit those captions. U1–U3 use the Urban Institute’s example data; T1–T2, H1, P1–P2 and M1–M4 adapt the original figures4papers code/data. T3 and H2–H4 are synthetic demonstrations. [Data and source records](examples/data/README.md) identify the inputs. The R1 renderings remain in the Git history.

| Figure / ID | Example | Previews | Renderer |
|---|---|---|---|
| 1 / U1 | Education Accounts for One-Fifth of State and Local Spending | [Styled](docs/assets/examples/references/styled/urban-spending-bars.png) · [Minimal](docs/assets/examples/references/minimal/urban-spending-bars.png) | [Source](examples/reference_gallery/scripts/render_urban_samples.py) |
| 2 / U2 | Trust Fund Depletion Raises Projected Poverty Across Groups | [Styled](docs/assets/examples/references/styled/urban-poverty-paired-bars.png) · [Minimal](docs/assets/examples/references/minimal/urban-poverty-paired-bars.png) | [Source](examples/reference_gallery/scripts/render_urban_samples.py) |
| 3 / U3 | Home-Equity Debt Rebounds but Remains Below Its Earlier Peak | [Styled](docs/assets/examples/references/styled/urban-home-equity-lines.png) · [Minimal](docs/assets/examples/references/minimal/urban-home-equity-lines.png) | [Source](examples/reference_gallery/scripts/render_urban_samples.py) |
| 4 / T1 | VIGIL Maintains the Highest Score After Post-Training | [Styled](docs/assets/examples/references/styled/template-posttraining-lines.png) · [Minimal](docs/assets/examples/references/minimal/template-posttraining-lines.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 5 / T2 | ImmunoStruct Leads the IEDB AUROC Comparison | [Styled](docs/assets/examples/references/styled/template-iedb-bars.png) · [Minimal](docs/assets/examples/references/minimal/template-iedb-bars.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 6 / T3 | A Highlighted Method Can Sit Within the Comparison Group | [Styled](docs/assets/examples/references/styled/template-emphasis-lines.png) · [Minimal](docs/assets/examples/references/minimal/template-emphasis-lines.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 7 / H1 | Original Benchmark | [Styled](docs/assets/examples/references/styled/focus-original-benchmark.png) · [Minimal](docs/assets/examples/references/minimal/focus-original-benchmark.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 8 / H2 | Learning Curves | [Styled](docs/assets/examples/references/styled/focus-learning-curves.png) · [Minimal](docs/assets/examples/references/minimal/focus-learning-curves.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 9 / H3 | A Trajectory in Context | [Styled](docs/assets/examples/references/styled/focus-reference-trajectories.png) · [Minimal](docs/assets/examples/references/minimal/focus-reference-trajectories.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 10 / H4 | Crossing Response Curves | [Styled](docs/assets/examples/references/styled/focus-parameter-response.png) · [Minimal](docs/assets/examples/references/minimal/focus-parameter-response.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 11 / P1 | VIGIL Scores Highest on Every Model and Benchmark | [Styled](docs/assets/examples/references/styled/repository-radar.png) · [Minimal](docs/assets/examples/references/minimal/repository-radar.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 12 / P2 | Post-Training Performance with the R2 Categorical Palette | [Styled](docs/assets/examples/references/styled/repository-posttraining.png) · [Minimal](docs/assets/examples/references/minimal/repository-posttraining.png) | [Source](examples/reference_gallery/scripts/render_reference_collection.py) |
| 13 / M1 | ImmunoStruct Leads on All Three IEDB Metrics (lollipop small multiples) | [Styled](docs/assets/examples/references/styled/iedb-three-metrics.png) · [Minimal](docs/assets/examples/references/minimal/iedb-three-metrics.png) | [Source](examples/reference_gallery/scripts/render_multipanel_examples.py) |
| 14 / M2 | Brute-Force Composition Across Prompts and Tasks | [Styled](docs/assets/examples/references/styled/brute-force-eight-panels.png) · [Minimal](docs/assets/examples/references/minimal/brute-force-eight-panels.png) | [Source](examples/reference_gallery/scripts/render_multipanel_examples.py) |
| 15 / M3 | Conditional Distributions and Representation Space | [Styled](docs/assets/examples/references/styled/concept-two-panels.png) · [Minimal](docs/assets/examples/references/minimal/concept-two-panels.png) | [Source](examples/reference_gallery/scripts/render_multipanel_examples.py) |
| 16 / M4 | Publication Trends in Text-Only and Multimodal Work | [Styled](docs/assets/examples/references/styled/publication-trends-two-panels.png) · [Minimal](docs/assets/examples/references/minimal/publication-trends-two-panels.png) | [Source](examples/reference_gallery/scripts/render_multipanel_examples.py) |

Regenerate the references with `python examples/reference_gallery/render.py`, or add `--minimal`; add `--update-previews` to refresh these README images. The [reference-gallery instructions](examples/reference_gallery/README.md) explain where to find the combined PDF, individual exports and lorem ipsum article proofs. All 16 figures are 6.75 inches wide; M2 and M3 were rearranged (4 × 2 and 2 × 1 panels) to fit.

### Reusable starter templates

These thirteen examples use illustrative data. Copy the nearest script, replace its data and captions, and run it; the shared library handles the styling and layout. See the [template guide](templates/README.md) for inputs and customization.

| Starter script | Example | Previews |
|---|---|---|
| [line_plot.py](templates/line_plot.py) | Categorical lines with bands and end labels | [Styled](docs/assets/examples/templates/styled/line_plot.png) · [Minimal](docs/assets/examples/templates/minimal/line_plot.png) |
| [emphasis_lines.py](templates/emphasis_lines.py) | One cobalt series against labelled gray references | [Styled](docs/assets/examples/templates/styled/emphasis_lines.png) · [Minimal](docs/assets/examples/templates/minimal/emphasis_lines.png) |
| [horizontal_bars.py](templates/horizontal_bars.py) | Ranked horizontal bars with errors | [Styled](docs/assets/examples/templates/styled/horizontal_bars.png) · [Minimal](docs/assets/examples/templates/minimal/horizontal_bars.png) |
| [grouped_bars.py](templates/grouped_bars.py) | Grouped bar comparisons | [Styled](docs/assets/examples/templates/styled/grouped_bars.png) · [Minimal](docs/assets/examples/templates/minimal/grouped_bars.png) |
| [stacked_bars.py](templates/stacked_bars.py) | Stacked composition bars | [Styled](docs/assets/examples/templates/styled/stacked_bars.png) · [Minimal](docs/assets/examples/templates/minimal/stacked_bars.png) |
| [area_plot.py](templates/area_plot.py) | Cumulative area and line series | [Styled](docs/assets/examples/templates/styled/area_plot.png) · [Minimal](docs/assets/examples/templates/minimal/area_plot.png) |
| [multi_panel.py](templates/multi_panel.py) | Shared-scale panel grid | [Styled](docs/assets/examples/templates/styled/multi_panel.png) · [Minimal](docs/assets/examples/templates/minimal/multi_panel.png) |
| [radar_plot.py](templates/radar_plot.py) | Radar profiles on a common scale | [Styled](docs/assets/examples/templates/styled/radar_plot.png) · [Minimal](docs/assets/examples/templates/minimal/radar_plot.png) |
| [scatter_plot.py](templates/scatter_plot.py) | Grouped scatter with a reference line | [Styled](docs/assets/examples/templates/styled/scatter_plot.png) · [Minimal](docs/assets/examples/templates/minimal/scatter_plot.png) |
| [heatmap.py](templates/heatmap.py) | Annotated correlation matrix | [Styled](docs/assets/examples/templates/styled/heatmap.png) · [Minimal](docs/assets/examples/templates/minimal/heatmap.png) |
| [distribution.py](templates/distribution.py) | Every observation with box summaries | [Styled](docs/assets/examples/templates/styled/distribution.png) · [Minimal](docs/assets/examples/templates/minimal/distribution.png) |
| [dot_plot.py](templates/dot_plot.py) | Several series on one shared axis (radar alternative) | [Styled](docs/assets/examples/templates/styled/dot_plot.png) · [Minimal](docs/assets/examples/templates/minimal/dot_plot.png) |
| [custom_panels.py](templates/custom_panels.py) | Custom equations and scatter panels | [Styled](docs/assets/examples/templates/styled/custom_panels.png) · [Minimal](docs/assets/examples/templates/minimal/custom_panels.png) |

Run `python templates/render_all.py` to rebuild all thirteen, or add `--minimal` for white backgrounds without captions.

## Start a plot

Install Arial Regular, Bold and Italic on the rendering machine. Without Arial, the library uses Liberation Sans or Arimo, which have identical glyph widths, and prints a warning. Then:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[examples]'
python templates/line_plot.py
python templates/line_plot.py --minimal
```

Outputs are PDF, PNG and SVG in `build/templates/`. Minimal output goes in `build/templates/minimal/`: white figure and plot backgrounds, no figure title, subtitle, source or notes. Axis/panel labels, legends, typography and data colors remain.

For direct use:

```python
import plotting_resources as plots

fig, axes = plots.figure()
ax = axes[0, 0]
plots.line(ax, [1, 2, 3], [4, 7, 6], 'Observed')
ax.set(xlabel='Step', ylabel='Response')  # The y-axis title is moved above the axis.
plots.end_labels(ax)                      # Label the line at its end instead of a legend.
plots.export(fig, 'build/my-plot', title='An example',
             source='Source: Illustrative values.', notes='Notes: Replace with your data.')
# Add minimal=True to export a caption-free figure on white.
```

## Rebuild the collections

```sh
python -m unittest discover -s tests
python templates/render_all.py
python examples/reference_gallery/render.py
python templates/render_all.py --minimal
python examples/reference_gallery/render.py --minimal
```

The reference runner regenerates every figure from its source data at native scale, with data, font, bounds, overlap and panel-count checks. None of the checks depends on exact figure heights, so the build is stable across fonts and Matplotlib versions. No saved export is needed.

## Repository layout

```text
src/plotting_resources/       Shared R2 theme, chart helpers, measured layout/export, selected_style.json
templates/                   Thirteen editable starters and the collection runner
examples/reference_gallery/  R2 renderers for the 16 reference figures and article proofs
examples/data/               Reference inputs and provenance
docs/                        Style guide, decisions, setup and curated previews
studies/                     Historical research, scripts and small decision records
third_party/                 Attributed upstream code and applicable licenses
tests/                       Data, layout and rendering-mode checks
build/                       Ignored generated figures, review books and local history
```

Full generated galleries, PDFs and environments are excluded from Git; the curated README previews are versioned. Historical local exports are preserved in `build/legacy/`; source, data and decision records are versioned. See [upstream provenance](third_party/README.md): the root MIT license does not replace the licenses attached to upstream examples or data.
