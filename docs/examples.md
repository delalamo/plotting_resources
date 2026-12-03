# All example plots

Every example in both rendering modes. **Styled** is the complete figure: white plot area on the pale-blue block, with title, subtitle, source and notes. **Minimal** is the same chart on white without those captions, for placing in a paper whose own caption carries them. All figures are at most 6.75 inches wide; select an image to open it at full size (300 dpi).

Regenerate the images with `python examples/reference_gallery/render.py --update-previews` (add `--minimal` for the minimal set) and `python templates/render_all.py` (copy the PNGs from `build/templates/`). See the [README](../README.md) for setup and the [style guide](style-guide.md) for the rules.

## Contents

- [Reference figures](#reference-figures): 16 figures from real and synthetic data
- [Starter templates](#starter-templates): 13 editable scripts with illustrative data

## Reference figures

U1–U3 use the Urban Institute’s example data; T1–T2, H1, P1–P2 and M1–M4 adapt the original [figures4papers](https://github.com/ChenLiu-1996/figures4papers) code and data (CC BY-NC 4.0). T3 and H2–H4 are synthetic. See the [reference-gallery notes](../examples/reference_gallery/README.md).

### 1. U1: Education Accounts for One-Fifth of State and Local Spending

Renderer: [render_urban_samples.py](../examples/reference_gallery/scripts/render_urban_samples.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/urban-spending-bars.png" alt="Education Accounts for One-Fifth of State and Local Spending, styled" width="100%">](assets/examples/references/styled/urban-spending-bars.png) | [<img src="assets/examples/references/minimal/urban-spending-bars.png" alt="Education Accounts for One-Fifth of State and Local Spending, minimal" width="100%">](assets/examples/references/minimal/urban-spending-bars.png) |

### 2. U2: Trust Fund Depletion Raises Projected Poverty Across Groups

Renderer: [render_urban_samples.py](../examples/reference_gallery/scripts/render_urban_samples.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/urban-poverty-paired-bars.png" alt="Trust Fund Depletion Raises Projected Poverty Across Groups, styled" width="100%">](assets/examples/references/styled/urban-poverty-paired-bars.png) | [<img src="assets/examples/references/minimal/urban-poverty-paired-bars.png" alt="Trust Fund Depletion Raises Projected Poverty Across Groups, minimal" width="100%">](assets/examples/references/minimal/urban-poverty-paired-bars.png) |

### 3. U3: Home-Equity Debt Rebounds but Remains Below Its Earlier Peak

Renderer: [render_urban_samples.py](../examples/reference_gallery/scripts/render_urban_samples.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/urban-home-equity-lines.png" alt="Home-Equity Debt Rebounds but Remains Below Its Earlier Peak, styled" width="100%">](assets/examples/references/styled/urban-home-equity-lines.png) | [<img src="assets/examples/references/minimal/urban-home-equity-lines.png" alt="Home-Equity Debt Rebounds but Remains Below Its Earlier Peak, minimal" width="100%">](assets/examples/references/minimal/urban-home-equity-lines.png) |

### 4. T1: VIGIL Maintains the Highest Score After Post-Training

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/template-posttraining-lines.png" alt="VIGIL Maintains the Highest Score After Post-Training, styled" width="100%">](assets/examples/references/styled/template-posttraining-lines.png) | [<img src="assets/examples/references/minimal/template-posttraining-lines.png" alt="VIGIL Maintains the Highest Score After Post-Training, minimal" width="100%">](assets/examples/references/minimal/template-posttraining-lines.png) |

### 5. T2: ImmunoStruct Leads the IEDB AUROC Comparison

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/template-iedb-bars.png" alt="ImmunoStruct Leads the IEDB AUROC Comparison, styled" width="100%">](assets/examples/references/styled/template-iedb-bars.png) | [<img src="assets/examples/references/minimal/template-iedb-bars.png" alt="ImmunoStruct Leads the IEDB AUROC Comparison, minimal" width="100%">](assets/examples/references/minimal/template-iedb-bars.png) |

### 6. T3: A Highlighted Method Can Sit Within the Comparison Group

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/template-emphasis-lines.png" alt="A Highlighted Method Can Sit Within the Comparison Group, styled" width="100%">](assets/examples/references/styled/template-emphasis-lines.png) | [<img src="assets/examples/references/minimal/template-emphasis-lines.png" alt="A Highlighted Method Can Sit Within the Comparison Group, minimal" width="100%">](assets/examples/references/minimal/template-emphasis-lines.png) |

### 7. H1: Original Benchmark

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/focus-original-benchmark.png" alt="Original Benchmark, styled" width="100%">](assets/examples/references/styled/focus-original-benchmark.png) | [<img src="assets/examples/references/minimal/focus-original-benchmark.png" alt="Original Benchmark, minimal" width="100%">](assets/examples/references/minimal/focus-original-benchmark.png) |

### 8. H2: Learning Curves

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/focus-learning-curves.png" alt="Learning Curves, styled" width="100%">](assets/examples/references/styled/focus-learning-curves.png) | [<img src="assets/examples/references/minimal/focus-learning-curves.png" alt="Learning Curves, minimal" width="100%">](assets/examples/references/minimal/focus-learning-curves.png) |

### 9. H3: A Trajectory in Context

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/focus-reference-trajectories.png" alt="A Trajectory in Context, styled" width="100%">](assets/examples/references/styled/focus-reference-trajectories.png) | [<img src="assets/examples/references/minimal/focus-reference-trajectories.png" alt="A Trajectory in Context, minimal" width="100%">](assets/examples/references/minimal/focus-reference-trajectories.png) |

### 10. H4: Crossing Response Curves

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/focus-parameter-response.png" alt="Crossing Response Curves, styled" width="100%">](assets/examples/references/styled/focus-parameter-response.png) | [<img src="assets/examples/references/minimal/focus-parameter-response.png" alt="Crossing Response Curves, minimal" width="100%">](assets/examples/references/minimal/focus-parameter-response.png) |

### 11. P1: VIGIL Scores Highest on Every Model and Benchmark

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/repository-radar.png" alt="VIGIL Scores Highest on Every Model and Benchmark, styled" width="100%">](assets/examples/references/styled/repository-radar.png) | [<img src="assets/examples/references/minimal/repository-radar.png" alt="VIGIL Scores Highest on Every Model and Benchmark, minimal" width="100%">](assets/examples/references/minimal/repository-radar.png) |

### 12. P2: Post-Training Performance with the R2 Categorical Palette

Renderer: [render_reference_collection.py](../examples/reference_gallery/scripts/render_reference_collection.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/repository-posttraining.png" alt="Post-Training Performance with the R2 Categorical Palette, styled" width="100%">](assets/examples/references/styled/repository-posttraining.png) | [<img src="assets/examples/references/minimal/repository-posttraining.png" alt="Post-Training Performance with the R2 Categorical Palette, minimal" width="100%">](assets/examples/references/minimal/repository-posttraining.png) |

### 13. M1: ImmunoStruct Leads on All Three IEDB Metrics (lollipop small multiples)

Renderer: [render_multipanel_examples.py](../examples/reference_gallery/scripts/render_multipanel_examples.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/iedb-three-metrics.png" alt="ImmunoStruct Leads on All Three IEDB Metrics (lollipop small multiples), styled" width="100%">](assets/examples/references/styled/iedb-three-metrics.png) | [<img src="assets/examples/references/minimal/iedb-three-metrics.png" alt="ImmunoStruct Leads on All Three IEDB Metrics (lollipop small multiples), minimal" width="100%">](assets/examples/references/minimal/iedb-three-metrics.png) |

### 14. M2: Brute-Force Composition Across Prompts and Tasks

Renderer: [render_multipanel_examples.py](../examples/reference_gallery/scripts/render_multipanel_examples.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/brute-force-eight-panels.png" alt="Brute-Force Composition Across Prompts and Tasks, styled" width="100%">](assets/examples/references/styled/brute-force-eight-panels.png) | [<img src="assets/examples/references/minimal/brute-force-eight-panels.png" alt="Brute-Force Composition Across Prompts and Tasks, minimal" width="100%">](assets/examples/references/minimal/brute-force-eight-panels.png) |

### 15. M3: Conditional Distributions and Representation Space

Renderer: [render_multipanel_examples.py](../examples/reference_gallery/scripts/render_multipanel_examples.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/concept-two-panels.png" alt="Conditional Distributions and Representation Space, styled" width="100%">](assets/examples/references/styled/concept-two-panels.png) | [<img src="assets/examples/references/minimal/concept-two-panels.png" alt="Conditional Distributions and Representation Space, minimal" width="100%">](assets/examples/references/minimal/concept-two-panels.png) |

### 16. M4: Publication Trends in Text-Only and Multimodal Work

Renderer: [render_multipanel_examples.py](../examples/reference_gallery/scripts/render_multipanel_examples.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/references/styled/publication-trends-two-panels.png" alt="Publication Trends in Text-Only and Multimodal Work, styled" width="100%">](assets/examples/references/styled/publication-trends-two-panels.png) | [<img src="assets/examples/references/minimal/publication-trends-two-panels.png" alt="Publication Trends in Text-Only and Multimodal Work, minimal" width="100%">](assets/examples/references/minimal/publication-trends-two-panels.png) |

## Starter templates

Copy the nearest script, replace its data and captions, and run it. See the [template guide](../templates/README.md).

### line_plot.py: Categorical lines with bands and end labels

Script: [line_plot.py](../templates/line_plot.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/line_plot.png" alt="Categorical lines with bands and end labels, styled" width="100%">](assets/examples/templates/styled/line_plot.png) | [<img src="assets/examples/templates/minimal/line_plot.png" alt="Categorical lines with bands and end labels, minimal" width="100%">](assets/examples/templates/minimal/line_plot.png) |

### emphasis_lines.py: One cobalt series against labelled gray references

Script: [emphasis_lines.py](../templates/emphasis_lines.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/emphasis_lines.png" alt="One cobalt series against labelled gray references, styled" width="100%">](assets/examples/templates/styled/emphasis_lines.png) | [<img src="assets/examples/templates/minimal/emphasis_lines.png" alt="One cobalt series against labelled gray references, minimal" width="100%">](assets/examples/templates/minimal/emphasis_lines.png) |

### horizontal_bars.py: Ranked horizontal bars with errors

Script: [horizontal_bars.py](../templates/horizontal_bars.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/horizontal_bars.png" alt="Ranked horizontal bars with errors, styled" width="100%">](assets/examples/templates/styled/horizontal_bars.png) | [<img src="assets/examples/templates/minimal/horizontal_bars.png" alt="Ranked horizontal bars with errors, minimal" width="100%">](assets/examples/templates/minimal/horizontal_bars.png) |

### grouped_bars.py: Grouped bar comparisons

Script: [grouped_bars.py](../templates/grouped_bars.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/grouped_bars.png" alt="Grouped bar comparisons, styled" width="100%">](assets/examples/templates/styled/grouped_bars.png) | [<img src="assets/examples/templates/minimal/grouped_bars.png" alt="Grouped bar comparisons, minimal" width="100%">](assets/examples/templates/minimal/grouped_bars.png) |

### stacked_bars.py: Stacked composition bars

Script: [stacked_bars.py](../templates/stacked_bars.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/stacked_bars.png" alt="Stacked composition bars, styled" width="100%">](assets/examples/templates/styled/stacked_bars.png) | [<img src="assets/examples/templates/minimal/stacked_bars.png" alt="Stacked composition bars, minimal" width="100%">](assets/examples/templates/minimal/stacked_bars.png) |

### area_plot.py: Cumulative area and line series

Script: [area_plot.py](../templates/area_plot.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/area_plot.png" alt="Cumulative area and line series, styled" width="100%">](assets/examples/templates/styled/area_plot.png) | [<img src="assets/examples/templates/minimal/area_plot.png" alt="Cumulative area and line series, minimal" width="100%">](assets/examples/templates/minimal/area_plot.png) |

### multi_panel.py: Shared-scale panel grid

Script: [multi_panel.py](../templates/multi_panel.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/multi_panel.png" alt="Shared-scale panel grid, styled" width="100%">](assets/examples/templates/styled/multi_panel.png) | [<img src="assets/examples/templates/minimal/multi_panel.png" alt="Shared-scale panel grid, minimal" width="100%">](assets/examples/templates/minimal/multi_panel.png) |

### radar_plot.py: Radar profiles on a common scale

Script: [radar_plot.py](../templates/radar_plot.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/radar_plot.png" alt="Radar profiles on a common scale, styled" width="100%">](assets/examples/templates/styled/radar_plot.png) | [<img src="assets/examples/templates/minimal/radar_plot.png" alt="Radar profiles on a common scale, minimal" width="100%">](assets/examples/templates/minimal/radar_plot.png) |

### scatter_plot.py: Grouped scatter with a reference line

Script: [scatter_plot.py](../templates/scatter_plot.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/scatter_plot.png" alt="Grouped scatter with a reference line, styled" width="100%">](assets/examples/templates/styled/scatter_plot.png) | [<img src="assets/examples/templates/minimal/scatter_plot.png" alt="Grouped scatter with a reference line, minimal" width="100%">](assets/examples/templates/minimal/scatter_plot.png) |

### heatmap.py: Annotated correlation matrix

Script: [heatmap.py](../templates/heatmap.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/heatmap.png" alt="Annotated correlation matrix, styled" width="100%">](assets/examples/templates/styled/heatmap.png) | [<img src="assets/examples/templates/minimal/heatmap.png" alt="Annotated correlation matrix, minimal" width="100%">](assets/examples/templates/minimal/heatmap.png) |

### distribution.py: Every observation with box summaries

Script: [distribution.py](../templates/distribution.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/distribution.png" alt="Every observation with box summaries, styled" width="100%">](assets/examples/templates/styled/distribution.png) | [<img src="assets/examples/templates/minimal/distribution.png" alt="Every observation with box summaries, minimal" width="100%">](assets/examples/templates/minimal/distribution.png) |

### dot_plot.py: Several series on one shared axis (radar alternative)

Script: [dot_plot.py](../templates/dot_plot.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/dot_plot.png" alt="Several series on one shared axis (radar alternative), styled" width="100%">](assets/examples/templates/styled/dot_plot.png) | [<img src="assets/examples/templates/minimal/dot_plot.png" alt="Several series on one shared axis (radar alternative), minimal" width="100%">](assets/examples/templates/minimal/dot_plot.png) |

### custom_panels.py: Custom equations and scatter panels

Script: [custom_panels.py](../templates/custom_panels.py)

| Styled | Minimal |
|---|---|
| [<img src="assets/examples/templates/styled/custom_panels.png" alt="Custom equations and scatter panels, styled" width="100%">](assets/examples/templates/styled/custom_panels.png) | [<img src="assets/examples/templates/minimal/custom_panels.png" alt="Custom equations and scatter panels, minimal" width="100%">](assets/examples/templates/minimal/custom_panels.png) |
