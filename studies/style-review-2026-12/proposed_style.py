"""Proposed revision of the plotting style ("R2"), for side-by-side review.

This is a study module, not a replacement for ``plotting_resources``. It
reuses the library's measured ``finish()`` layout (titles, footer, padding) and
changes the tokens and the axis treatment:

* data sits on a white plot area; the pale-blue identity moves to the outer
  figure block (or disappears entirely in minimal mode);
* no box frame, no dotted grid: one solid hairline y-grid and a dark baseline;
* a typographic hierarchy (11 pt title, 9.5 pt muted subtitle, 9 pt regular
  axis titles, 8.5 pt tick labels, 7.5 pt footer) instead of everything at 10 pt;
* a palette with the same cobalt/brick/gold identity but spread lightness and
  better colour-vision-deficiency separation, plus text-safe label variants;
* direct labels, horizontal y-axis titles and white separators in place of
  legends below the chart, rotated axis titles and dark bar outlines.
"""
from contextlib import contextmanager
import colorsys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb, to_hex

import plotting_resources as ps
from plotting_resources import theme as _theme

# --------------------------------------------------------------------------
# Tokens
# --------------------------------------------------------------------------
FONT = 'Arial'
CANVAS = '#EEF3F8'      # outer figure block: keeps the blue identity
PANEL = '#FFFFFF'       # data area: maximum contrast for every series
INK = '#1F2328'         # titles, direct labels
TEXT2 = '#52595F'       # subtitle, axis titles, tick labels
TEXT3 = '#6B7177'       # source and notes
GRID = '#E1E5E9'        # solid hairline grid
AXIS = '#3A3F44'        # zero/baseline
CONTEXT = '#B4BBC2'     # de-emphasised comparison series
CONTEXT_DARK = '#8D959C'

# Categorical palette: cobalt, brick, saffron, teal, orchid, sky.
PALETTE = ['#1D5591', '#C8463A', '#DDA52A', '#2A8C7D', '#C77CAB', '#7FB1DC']
NAMES = ['Cobalt', 'Brick', 'Saffron', 'Teal', 'Orchid', 'Sky']
COBALT, BRICK, SAFFRON, TEAL, ORCHID, SKY = PALETTE

SIZES = dict(title=11, subtitle=9.5, axis_title=9, tick=8.5, label=9,
             legend=9, panel_title=9.5, panel_letter=11, footer=7.5)
LINE = 1.75
MARKER = 4.2


def _luminance(color):
    c = np.array(to_rgb(color))
    c = np.where(c <= .03928, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return float(c @ [.2126, .7152, .0722])


def contrast(a, b='#FFFFFF'):
    la, lb = sorted([_luminance(a), _luminance(b)])
    return (lb + .05) / (la + .05)


def text_safe(color, background=PANEL, target=4.5):
    """Darken a series colour until it meets WCAG text contrast on background."""
    h, l, s = colorsys.rgb_to_hls(*to_rgb(color))
    while contrast(colorsys.hls_to_rgb(h, l, s), background) < target and l > 0:
        l -= .01
    return to_hex(colorsys.hls_to_rgb(h, l, s))


LABEL_COLORS = [text_safe(c) for c in PALETTE]

# Sequential (one hue, light -> dark) and diverging (brick <-> cobalt) scales.
SEQUENTIAL = LinearSegmentedColormap.from_list(
    'r2_cobalt', ['#F2F6FB', '#BFD3E8', '#7FA6CF', '#3F74AE', '#1D5591', '#0E2F55'])
DIVERGING = LinearSegmentedColormap.from_list(
    'r2_brick_cobalt', ['#8E2A22', '#C8463A', '#E9A79C', '#F6F4F2', '#A9C4E2', '#3F74AE', '#163F6E'])


# --------------------------------------------------------------------------
# Theme and axes
# --------------------------------------------------------------------------
def apply_theme():
    mpl.rcdefaults()
    mpl.rcParams.update({
        'font.family': FONT, 'font.size': SIZES['label'], 'text.color': INK,
        'text.hinting': 'none', 'mathtext.fontset': 'custom', 'mathtext.rm': FONT,
        'mathtext.it': FONT + ':italic', 'mathtext.bf': FONT + ':bold', 'mathtext.fallback': 'stix',
        'axes.labelsize': SIZES['axis_title'], 'axes.labelweight': 'normal', 'axes.labelcolor': TEXT2,
        'axes.titlesize': SIZES['panel_title'], 'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
        'axes.titlepad': 6, 'axes.titlecolor': INK, 'axes.facecolor': PANEL, 'axes.axisbelow': True,
        'axes.prop_cycle': mpl.cycler(color=PALETTE),
        'xtick.labelsize': SIZES['tick'], 'ytick.labelsize': SIZES['tick'],
        'xtick.color': AXIS, 'ytick.color': AXIS, 'xtick.labelcolor': TEXT2, 'ytick.labelcolor': TEXT2,
        'xtick.major.pad': 3, 'ytick.major.pad': 3,
        'legend.frameon': False, 'legend.fontsize': SIZES['legend'],
        'legend.handlelength': 1.4, 'legend.handletextpad': .5, 'legend.columnspacing': 1.4,
        'lines.linewidth': LINE, 'lines.markersize': MARKER, 'lines.solid_capstyle': 'round',
        'figure.facecolor': CANVAS, 'savefig.facecolor': CANVAS,
        'pdf.fonttype': 42, 'ps.fonttype': 42, 'svg.fonttype': 'none', 'savefig.dpi': 300,
        'image.cmap': 'r2_cobalt',
    })
    for cmap in (SEQUENTIAL, DIVERGING):
        if cmap.name not in mpl.colormaps:
            mpl.colormaps.register(cmap)


def style_axes(ax, grid='y', baseline=True):
    ax.set_facecolor(PANEL)
    for side, spine in ax.spines.items():
        spine.set_visible(side == 'bottom' and baseline)
        spine.set_color(AXIS)
        spine.set_linewidth(.8)
    ax.grid(False)
    for direction in grid:
        ax.grid(True, axis=direction, color=GRID, lw=.6, ls='-')
    ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', length=3 if baseline else 0, width=.8)
    ax.xaxis.labelpad = 5
    return ax


def figure(rows=1, cols=1, *, width=None, panel_height=None, sharex=False, sharey=False,
           grid='y', projection=None, xgap=None, ygap=.55, baseline=True):
    """Same physical chart geometry as ``plotting_resources.figure``."""
    apply_theme()
    single = rows * cols == 1
    width = width or ps.LAYOUT['default_native_chart_width_in']
    panel_height = panel_height or (2.2 if single else 1.65)
    left, right, bottom, top = .45, .18, .45, .35
    xgap = (.25 if sharey else .6) if xgap is None else xgap
    height = rows * panel_height + (rows - 1) * ygap + bottom + top
    panel_width = (width - left - right - (cols - 1) * xgap) / cols
    f, axes = plt.subplots(rows, cols, figsize=(width, height), squeeze=False, sharex=sharex,
                           sharey=sharey, subplot_kw={'projection': projection} if projection else None)
    f.subplots_adjust(left=left / width, right=1 - right / width, bottom=bottom / height,
                      top=1 - top / height, wspace=xgap / panel_width, hspace=ygap / panel_height)
    if projection is None:
        for ax in axes.flat:
            style_axes(ax, grid, baseline)
    return f, axes


def ylabel_top(ax, text, gap_pt=5):
    """Horizontal axis title above the y tick labels, aligned with their left edge."""
    ax.set_ylabel('')
    f = ax.figure
    f.canvas.draw()
    r = f.canvas.get_renderer()
    labels = [t for t in ax.get_yticklabels() if t.get_visible() and t.get_text()]
    left = min(t.get_window_extent(r).x0 for t in labels) if labels else ax.get_window_extent(r).x0
    dx = (left - ax.get_window_extent(r).x0) * 72 / f.dpi
    return ax.annotate(text, xy=(0, 1), xycoords='axes fraction', xytext=(dx, gap_pt),
                       textcoords='offset points', ha='left', va='bottom',
                       fontsize=SIZES['axis_title'], color=TEXT2, annotation_clip=False)


def panel_title(ax, title, letter=None, letter_gap_pt=15):
    """Bold panel letter (11 pt) followed by the bold panel title, left-aligned."""
    if letter is None:
        return ax.set_title(title, loc='left')
    width_in = ax.get_position().width * ax.figure.get_figwidth()
    t = ax.set_title(title, loc='left', x=letter_gap_pt / 72 / width_in)
    ax.text(0, 1, str(letter), transform=t.get_transform(), ha='left', va=t.get_verticalalignment(),
            fontsize=SIZES['panel_letter'], fontweight='bold', color=INK)
    return t


# --------------------------------------------------------------------------
# Marks
# --------------------------------------------------------------------------
def line(ax, x, y, label=None, *, color=COBALT, lw=LINE, marker=None, zorder=3, **kwargs):
    style = dict(color=color, lw=lw, label=label, zorder=zorder)
    if marker:
        style.update(marker=marker, ms=MARKER, mfc=color, mec=PANEL, mew=.9)
    return ax.plot(x, y, **(style | kwargs))[0]


def band(ax, x, lo, hi, color, alpha=.16):
    return ax.fill_between(x, lo, hi, color=color, alpha=alpha, lw=0, zorder=2)


def end_labels(ax, entries, *, dx_pt=6, min_gap_pt=11.5, fontsize=None, weight=None):
    """Label series at their right end; labels repel vertically to avoid overlap.

    entries: iterable of (x, y, text, color). The colour is darkened to a
    text-safe variant automatically.
    """
    f = ax.figure
    f.canvas.draw()
    k = f.dpi / 72
    items = sorted(((ax.transData.transform((x, y))[1], x, y, t, c) for x, y, t, c in entries))
    placed = []
    for yd, *rest in items:
        if placed and yd - placed[-1][0] < min_gap_pt * k:
            yd = placed[-1][0] + min_gap_pt * k
        placed.append([yd, *rest])
    # centre the stack on the original positions
    shift = np.mean([p[0] for p in placed]) - np.mean([i[0] for i in items])
    for p, (yd0, x, y, t, c) in zip(placed, items):
        ax.annotate(t, xy=(x, y), xytext=(dx_pt, (p[0] - shift - yd0) / k), textcoords='offset points',
                    va='center', ha='left', color=text_safe(c), fontsize=fontsize or SIZES['label'],
                    fontweight=weight or 'normal', annotation_clip=False)


def top_legend(ax, ncols=None, **kwargs):
    handles, labels = ax.get_legend_handles_labels()
    return ax.legend(handles, labels, loc='lower left', bbox_to_anchor=(0, 1.02), borderaxespad=0,
                     ncols=ncols or len(labels), **kwargs)


ERROR = dict(ecolor=AXIS, elinewidth=.8, capthick=.8, capsize=2.5)


# --------------------------------------------------------------------------
# Finishing: reuse the library's measured layout with revised tokens
# --------------------------------------------------------------------------
@contextmanager
def _tokens():
    saved = [(d, dict(d)) for d in (_theme.TYPE, _theme.STYLE, _theme.LAYOUT)]
    _theme.TYPE.update(titles_pt=SIZES['title'], base_text_pt=SIZES['subtitle'],
                       sources_pt=SIZES['footer'], notes_pt=SIZES['footer'])
    _theme.STYLE.update(ink=INK, muted=TEXT3, canvas=CANVAS, panel=PANEL)
    _theme.LAYOUT.update(title_to_subtitle_pt=2, subtitle_to_chart_content_pt=11,
                         source_gap_after_chart_pt=10, source_to_notes_gap_pt=2,
                         plot_labels_to_legend_pt=6)
    try:
        yield
    finally:
        for d, old in saved:
            d.clear()
            d.update(old)


def export(f, path, *, title='', subtitle='', source='', notes='', legend=False, formats=('pdf', 'png', 'svg'),
           **kwargs):
    with _tokens():
        ps.finish(f, title=title, subtitle=subtitle, source=source, notes=notes, legend=legend, **kwargs)
        for t in f.texts:
            flat = t.get_text().replace('\n', ' ')
            if subtitle and flat == subtitle:
                t.set_color(TEXT2)
            elif source and flat == source:
                t.set_color(TEXT3)
        return ps.export(f, path, formats=formats)
