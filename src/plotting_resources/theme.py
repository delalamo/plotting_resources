"""Style tokens, font setup, colour utilities and axes styling for the R2 style."""
from contextlib import contextmanager
from pathlib import Path
import colorsys
import json
import warnings

import numpy as np
import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, to_hex, to_rgb
from matplotlib.font_manager import FontProperties

ROOT = Path(__file__).resolve().parent
SETTINGS = json.loads((ROOT / 'selected_style.json').read_text())
TYPE = SETTINGS['typography']
LAYOUT = SETTINGS['layout']
PALETTE = SETTINGS['palette']
# STYLE merges colours and mark settings, so callers can write STYLE['panel'] or STYLE['line'].
STYLE = {**SETTINGS['colors'], **SETTINGS['marks']}
EMPHASIS = SETTINGS['emphasis']

COLORS = PALETTE['colors']
LABEL_COLORS = PALETTE['label_colors']
BLUE, BRICK, GOLD, TEAL, ORCHID, SKY = COLORS
COBALT, SAFFRON = BLUE, GOLD
MARKERS = ['o', 's', '^', 'D', 'v', 'P']

SEQUENTIAL = LinearSegmentedColormap.from_list('r2_sequential', SETTINGS['scales']['sequential'])
DIVERGING = LinearSegmentedColormap.from_list('r2_diverging', SETTINGS['scales']['diverging'])

_FONT = None


def font_family():
    """Return the first installed font from Arial and its metric-compatible fallbacks.

    Arial is preferred. Liberation Sans and Arimo have identical glyph widths, so
    layouts are unchanged; a warning reports the substitution.
    """
    global _FONT
    if _FONT:
        return _FONT
    for family in [TYPE['font'], *TYPE['fallback_fonts']]:
        try:
            for weight, style in [('normal', 'normal'), ('bold', 'normal'), ('normal', 'italic')]:
                font_manager.findfont(FontProperties(family=family, weight=weight, style=style),
                                      fallback_to_default=False)
        except ValueError:
            continue
        if family != TYPE['font']:
            warnings.warn(f"{TYPE['font']} is not installed; using the metric-compatible {family}. "
                          f"Install {TYPE['font']} for final exports.", stacklevel=3)
        _FONT = family
        return family
    raise RuntimeError(f"Install {TYPE['font']} (Regular, Bold and Italic) or one of "
                       f"{', '.join(TYPE['fallback_fonts'])} before rendering.")


def _rc():
    font = font_family()
    c = SETTINGS['colors']
    return {
        'font.family': font, 'font.size': TYPE['label_pt'], 'font.weight': 'normal',
        'text.color': c['ink'], 'text.usetex': False, 'text.hinting': 'none',
        'mathtext.fontset': 'custom', 'mathtext.default': 'it', 'mathtext.rm': font,
        'mathtext.it': f'{font}:italic', 'mathtext.bf': f'{font}:bold', 'mathtext.bfit': f'{font}:italic:bold',
        'mathtext.sf': font, 'mathtext.tt': font, 'mathtext.cal': 'STIXNonUnicode:italic',
        'mathtext.fallback': 'stix',
        'axes.labelsize': TYPE['axis_title_pt'], 'axes.labelweight': TYPE['axis_title_weight'],
        'axes.labelcolor': c['text2'], 'axes.titlesize': TYPE['panel_title_pt'],
        'axes.titleweight': TYPE['panel_title_weight'], 'axes.titlelocation': 'left',
        'axes.titlecolor': c['ink'], 'axes.titlepad': LAYOUT['panel_title_pad_pt'],
        'axes.axisbelow': True, 'axes.facecolor': c['panel'],
        'axes.prop_cycle': mpl.cycler(color=COLORS),
        'xtick.labelsize': TYPE['tick_pt'], 'ytick.labelsize': TYPE['tick_pt'],
        'xtick.color': c['axis'], 'ytick.color': c['axis'],
        'xtick.labelcolor': c['text2'], 'ytick.labelcolor': c['text2'],
        'xtick.major.pad': LAYOUT['tick_label_pad_pt'], 'ytick.major.pad': LAYOUT['tick_label_pad_pt'],
        'legend.frameon': False, 'legend.fontsize': TYPE['legend_pt'], 'legend.handlelength': 1.4,
        'legend.handletextpad': .5, 'legend.columnspacing': 1.4,
        'lines.linewidth': STYLE['line'], 'lines.markersize': STYLE['marker'],
        'lines.markeredgewidth': STYLE['marker_edge'], 'lines.solid_capstyle': 'round',
        'figure.facecolor': c['canvas'], 'savefig.facecolor': c['canvas'],
        'image.cmap': SEQUENTIAL.name,
        'pdf.fonttype': 42, 'ps.fonttype': 42, 'svg.fonttype': 'none', 'svg.hashsalt': 'paper-style',
        'savefig.dpi': SETTINGS['exports']['png_dpi'],
    }


def _register_colormaps():
    for cmap in (SEQUENTIAL, DIVERGING):
        if cmap.name not in mpl.colormaps:
            mpl.colormaps.register(cmap)


def apply_theme():
    """Set the R2 rcParams globally. Prefer ``with style():`` to restore them afterwards."""
    _register_colormaps()
    mpl.rcParams.update(_rc())


@contextmanager
def style():
    """Apply the R2 theme inside a block and restore the previous rcParams after it."""
    _register_colormaps()
    with mpl.rc_context(_rc()):
        yield


def style_axes(ax, grid='y', baseline=True):
    """White plot area, no box frame, solid hairline grid and an optional dark x baseline."""
    ax.set_facecolor(STYLE['panel'])
    ax.set_axisbelow(True)
    ax.grid(False, which='both')
    for side, spine in ax.spines.items():
        spine.set_visible(side == 'bottom' and baseline)
        spine.set_color(STYLE['axis'])
        spine.set_linewidth(STYLE['baseline_width'])
    for direction in grid:
        if direction not in 'xy':
            raise ValueError("grid must be '', 'x', 'y' or 'xy'")
        ax.grid(True, axis=direction, color=STYLE['grid'], lw=STYLE['grid_width'], ls='-')
    ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', length=STYLE['tick_length'] if baseline else 0, width=STYLE['baseline_width'])
    ax.xaxis.labelpad = LAYOUT['x_axis_title_pad_pt']
    return ax


def _luminance(color):
    c = np.array(to_rgb(color))
    c = np.where(c <= .03928, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return float(c @ [.2126, .7152, .0722])


def contrast(a, b='#FFFFFF'):
    """WCAG contrast ratio between two colours."""
    la, lb = sorted([_luminance(a), _luminance(b)])
    return (lb + .05) / (la + .05)


def text_safe(color, background=None, target=4.5):
    """Darken a colour until text in it reaches the target contrast on the background."""
    background = background or STYLE['panel']
    if to_hex(color).upper() in COLORS:
        return LABEL_COLORS[COLORS.index(to_hex(color).upper())]
    h, l, s = colorsys.rgb_to_hls(*to_rgb(color))
    while contrast(colorsys.hls_to_rgb(h, l, s), background) < target and l > 0:
        l -= .01
    return to_hex(colorsys.hls_to_rgb(h, l, s))
