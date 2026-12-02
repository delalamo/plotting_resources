"""Reusable scientific plotting in the selected R2 style."""
from .theme import (ROOT, SETTINGS, STYLE, TYPE, LAYOUT, PALETTE, EMPHASIS, COLORS, LABEL_COLORS, BLUE, BRICK, GOLD,
                    TEAL, ORCHID, SKY, COBALT, SAFFRON, SEQUENTIAL, DIVERGING, apply_theme, style, style_axes,
                    font_family, contrast, text_safe)
from .charts import (figure, max_chart_width, panel_title, rotated_ylabel, end_labels, reference_line, line, band, emphasis_lines,
                     area, bars, grouped_bars, stacked_bars, lollipop, scatter, distribution, heatmap, dot_plot, radar)
from .layout import finish, export

__version__ = "0.2.0"
