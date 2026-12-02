# Adopted plotting decisions

The complete specification is in [style-guide.md](style-guide.md); executable settings are in `src/plotting_resources/selected_style.json`. The current style is **R2**, adopted on 2 December 2026 after the [December 2026 style review](../studies/style-review-2026-12/README.md).

| Decision | Selected setting |
|---|---|
| Surfaces | White plot area; pale-blue `#EEF3F8` figure block |
| Frame and grid | No box frame; 0.8 pt baseline; solid 0.6 pt `#E1E5E9` grid on the value axis |
| Typography | Arial hierarchy: 11 pt bold title, 9.5 pt subtitle, 9 pt regular axis titles, 8.5 pt ticks, 7.5 pt source and notes |
| Font fallback | Liberation Sans or Arimo (identical glyph widths to Arial), with a warning, when Arial is missing |
| Y-axis title | Horizontal, above the tick labels; rotated when the panel has a title |
| Palette | R2: cobalt `#1D5591`, brick `#C8463A`, saffron `#DDA52A`, teal `#2A8C7D`, orchid `#C77CAB`, sky `#7FB1DC`; six categories at most; text-safe label variants |
| Continuous scales | Cobalt sequential; brick–cobalt diverging centred at zero |
| Labels and legends | Direct end labels by default; otherwise a legend above the chart |
| Emphasis | 2.4 pt cobalt focus with markers; solid 1.1 pt gray references, all labelled |
| Bars | No outlines; white gaps between grouped bars and stacked segments |
| Panel letters | 11 pt bold, lowercase |
| Width | 6.25 in native chart; 6.75 in complete figure, equal to the article text width. **Hard limit**: no figure may be wider (`max_figure_width_in`) |
| Outer padding | 18 pt left and right; 13.5 pt top and bottom |
| Minimal mode | White surfaces; no figure title, subtitle, source or notes |
| Math | Arial letters; STIX only for missing symbols |
| Reference gallery | Re-rendered in R2 with the library helpers and live settings; M1 as lollipop small multiples; P1 keeps its original per-benchmark radial scales; M2 (4 × 2) and M3 (2 × 1) rearranged to fit 6.75 in |

## Superseded

| Earlier decision | Superseded by |
|---|---|
| R1 palette (cobalt `#285F96`, brick `#B9413A`, old gold `#A68517`, plus six extensions) | R2 palette |
| Plot background `#D8E8F4`, figure `#EDF4F9` | White plot area, `#EEF3F8` figure block |
| Four-sided `#566C7B` frame; dotted xy grid | Baseline plus solid value-axis grid |
| Uniform 10 pt Arial; bold axis titles; 8 pt footer | R2 type hierarchy |
| Legends below the chart | Direct labels, or a legend above the chart |
| Dashed gray emphasis references | Solid, labelled gray references |
| Regular-weight panel letters | Bold panel letters |

Earlier beige palettes, cool-only alternatives, 50%-height blocks and 6/7 pt footer alternatives remain historical studies. Interactive chart behaviour has not been adopted; production exports are PDF, PNG and SVG.
