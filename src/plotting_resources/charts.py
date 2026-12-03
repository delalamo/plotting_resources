"""Data-preserving chart helpers and native-size panel creation (R2 style).

Values are never transformed: no renormalisation, smoothing or rescaling. Sizes
are physical inches and points; text is never scaled to fit.
"""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

from .theme import (SETTINGS, STYLE, TYPE, LAYOUT, EMPHASIS, COLORS, BLUE, MARKERS, SEQUENTIAL, DIVERGING,
                    apply_theme, style_axes, contrast, text_safe)

ERROR = dict(ecolor=STYLE['axis'], elinewidth=STYLE['error'], capthick=STYLE['error'], capsize=STYLE['cap'])


def _color(index, color):
    if color is not None:
        return color
    if index >= len(COLORS):
        raise ValueError(f'Only {len(COLORS)} categorical colours are defined. Group categories, use '
                         'emphasis_lines(), or pass a deliberate colour mapping.')
    return COLORS[index]


def _text_on(fill):
    """Ink or white, whichever contrasts more with a fill colour."""
    return 'white' if contrast(fill, 'white') >= contrast(fill, STYLE['ink']) else STYLE['ink']


# --------------------------------------------------------------------------
# Figure and panel structure
# --------------------------------------------------------------------------
def figure(rows=1, cols=1, *, width=None, panel_height=None, sharex=False, sharey=False, grid='y',
           projection=None, baseline=True):
    """Return (figure, 2-D axes array). Sizes are inches; text is never scaled.

    The default chart is 6.25 in wide; export() adds 18 pt padding on each
    side for a 6.75 in (text-width) figure. panel_height sets only the axes.
    """
    if rows < 1 or cols < 1:
        raise ValueError('rows and cols must be positive')
    apply_theme()
    single = rows * cols == 1
    width = LAYOUT['default_native_chart_width_in'] if width is None else width
    widest = max_chart_width()
    if width > widest + 1e-9:
        raise ValueError(f'width={width:g} in exceeds the {widest:g} in chart limit: complete figures may be at most '
                         f"{LAYOUT['max_figure_width_in']:g} in wide. Rearrange panels instead of widening.")
    panel_height = panel_height or LAYOUT['single_panel_height_in' if single else 'multi_panel_height_in']
    m, gaps = LAYOUT['margins_in'], LAYOUT['panel_gap_in']
    xgap = gaps['shared_y'] if sharey else gaps['independent']
    ygap = gaps['vertical']
    height = rows * panel_height + (rows - 1) * ygap + m['bottom'] + m['top']
    panel_width = (width - m['left'] - m['right'] - (cols - 1) * xgap) / cols
    if panel_width <= .5:
        raise ValueError('Increase width or reduce the column count.')
    f, axes = plt.subplots(rows, cols, figsize=(width, height), squeeze=False, sharex=sharex, sharey=sharey,
                           subplot_kw={'projection': projection} if projection else None)
    f.subplots_adjust(left=m['left'] / width, right=1 - m['right'] / width, bottom=m['bottom'] / height,
                      top=1 - m['top'] / height, wspace=xgap / panel_width, hspace=ygap / panel_height)
    if projection is None:
        for ax in axes.flat:
            style_axes(ax, grid, baseline)
    return f, axes


def max_chart_width():
    """Widest native chart (inches) whose complete figure stays within max_figure_width_in."""
    return LAYOUT['max_figure_width_in'] - 2 * LAYOUT['outer_padding_pt']['horizontal'] / 72


def panel_title(ax, title, letter=None, letter_gap_pt=15):
    """Bold panel title, optionally preceded by a bold 11 pt panel letter."""
    if letter is None:
        return ax.set_title(title, loc='left')
    width_in = ax.get_position().width * ax.figure.get_figwidth()
    t = ax.set_title(title, loc='left', x=letter_gap_pt / 72 / width_in)
    ax.text(0, 1, str(letter), transform=t.get_transform(), ha='left', va=t.get_verticalalignment(),
            fontsize=TYPE['panel_letter_pt'], fontweight=TYPE['panel_letter_weight'], color=STYLE['ink'])
    return t


def rotated_ylabel(ax):
    """Keep this axis's y title rotated beside the axis instead of moving it above the axis."""
    ax._paper_rotated_ylabel = True
    return ax


def end_labels(ax, entries=None, *, bold=(), min_gap_pt=None, offset_pt=None):
    """Label series at their right ends instead of using a legend.

    entries: iterable of (x, y, text, colour); by default every labelled line on
    the axes. Labels are placed when the figure is finished, after limits are
    final: on the figure block, ``offset_pt`` clear of the plot's right edge, at
    their series' y, wrapped beyond ``end_label_max_width_pt`` and spaced
    vertically by their measured height so they never overlap. Colours are darkened
    to text-safe variants; names in ``bold`` are set in bold.
    """
    if entries is None:
        entries = []
        for line in ax.lines:
            label = line.get_label()
            if label.startswith('_'):
                continue
            x, y = np.asarray(line.get_xdata(), float), np.asarray(line.get_ydata(), float)
            ok = np.isfinite(x) & np.isfinite(y)
            if ok.any():
                entries.append((x[ok][-1], y[ok][-1], label, line.get_color()))
            line._paper_direct_label = True
    stored = getattr(ax, '_paper_end_labels', [])
    stored.append(dict(entries=list(entries), bold=set(bold),
                       min_gap_pt=min_gap_pt or LAYOUT['end_label_min_gap_pt'],
                       offset_pt=LAYOUT['end_label_offset_pt'] if offset_pt is None else offset_pt))
    ax._paper_end_labels = stored


def reference_line(ax, value, *, orientation='h', label=None, label_at=None):
    """Thin dashed reference (control level, y = x, a threshold) behind the data."""
    kw = dict(color=STYLE['context_dark'], lw=STYLE['baseline_width'], ls=(0, (3, 3)), zorder=1)
    line = ax.axhline(value, **kw) if orientation == 'h' else ax.axvline(value, **kw)
    if label:
        if orientation == 'h':
            ax.annotate(label, (1, value), xycoords=('axes fraction', 'data'), xytext=(-2, 3),
                        textcoords='offset points', ha='right', va='bottom', fontsize=TYPE['annotation_pt'],
                        color=STYLE['text2'])
        else:
            ax.annotate(label, (value, 1 if label_at is None else label_at),
                        xycoords=('data', 'axes fraction' if label_at is None else 'data'), xytext=(4, -2),
                        textcoords='offset points', ha='left', va='top', fontsize=TYPE['annotation_pt'],
                        color=STYLE['text2'])
    return line


# --------------------------------------------------------------------------
# Lines and areas
# --------------------------------------------------------------------------
def line(ax, x, y, label, *, index=0, color=None, marker=False, **kwargs):
    """A categorical series. Markers, when requested, are filled with a white halo."""
    color = _color(index, color)
    style = dict(color=color, lw=STYLE['line'], label=label, zorder=3)
    if marker:
        style.update(marker=MARKERS[index % len(MARKERS)] if marker is True else marker, ms=STYLE['marker'],
                     mfc=color, mec=STYLE['panel'], mew=STYLE['marker_edge'])
    return ax.plot(x, y, **(style | kwargs))[0]


def band(ax, x, low, high, *, index=0, color=None, alpha=None):
    """Uncertainty band (for example ±1 SD) in the series colour."""
    return ax.fill_between(x, low, high, color=_color(index, color), lw=0, zorder=2,
                           alpha=STYLE['band_alpha'] if alpha is None else alpha)


def emphasis_lines(ax, x, focus, references, *, focus_label='Selected method', markers=True, labels=True):
    """One cobalt focus series drawn last, against thin solid gray references.

    references is an ordered mapping {name: y_values}. With labels=True every
    series is labelled at its right end; otherwise use the shared legend.
    """
    entries = []
    for label, y in references.items():
        handle = ax.plot(x, y, color=EMPHASIS['reference_color'], lw=EMPHASIS['reference_width'], alpha=1,
                         zorder=2, label=label)[0]
        handle._paper_legend_priority = 1
        if labels:
            handle._paper_direct_label = True
            entries.append((np.asarray(x)[-1], np.asarray(y)[-1], label, EMPHASIS['reference_label_color']))
    focus_handle = line(ax, x, focus, focus_label, color=EMPHASIS['focus_color'], lw=EMPHASIS['focus_width'],
                        marker='o' if markers else False, zorder=4)
    focus_handle._paper_legend_priority = 0
    if labels:
        focus_handle._paper_direct_label = True
        entries.append((np.asarray(x)[-1], np.asarray(focus)[-1], focus_label, EMPHASIS['focus_color']))
        end_labels(ax, entries, bold={focus_label}, min_gap_pt=10.5)
    return focus_handle


def area(ax, x, y, label, *, index=0, color=None, alpha=None):
    """A line with a light fill to zero. Overlapping fills stay legible on white."""
    color = _color(index, color)
    handle = line(ax, x, y, label, color=color)
    ax.fill_between(x, 0, y, color=color, lw=0, zorder=1, alpha=STYLE['area_alpha'] if alpha is None else alpha)
    return handle


# --------------------------------------------------------------------------
# Bars
# --------------------------------------------------------------------------
def _bold_tick(axis, index):
    """Bold the category label at index, also on shared axes whose labels are hidden."""
    tick = axis.get_major_ticks()[index]
    for label in (tick.label1, tick.label2):
        label.set_fontweight('bold')
        label.set_color(STYLE['ink'])


def _value_axis(ax, horizontal):
    """Move the baseline and grid to the value axis of a bar chart."""
    if horizontal:
        ax.spines['bottom'].set_visible(False)
        ax.spines['left'].set_visible(True)
        ax.spines['left'].set_color(STYLE['axis'])
        ax.spines['left'].set_linewidth(STYLE['baseline_width'])
        ax.grid(False, axis='y')
        ax.grid(True, axis='x', color=STYLE['grid'], lw=STYLE['grid_width'])
        ax.tick_params(axis='x', length=0)
        ax.tick_params(axis='y', length=0)


def bars(ax, labels, values, *, errors=None, horizontal=False, highlight=None, color=None, value_format=None,
         value_axis=True):
    """Single-series bars; highlight is a zero-based index drawn in cobalt against gray.

    With value_format, each bar is labelled; value_axis=False then removes the
    redundant numeric axis and grid.
    """
    values = np.asarray(values, dtype=float)
    x = np.arange(len(labels))
    if values.shape != (len(labels),):
        raise ValueError('One value is required for each label.')
    if color is not None:
        colors = color
    elif highlight is not None:
        colors = [BLUE if i == highlight else STYLE['context'] for i in range(len(labels))]
    else:
        colors = BLUE
    err = np.zeros_like(values) if errors is None else np.asarray(errors, dtype=float)
    common = dict(color=colors, lw=0, error_kw=ERROR | (dict(capsize=0) if horizontal else {}))
    if horizontal:
        result = ax.barh(x, values, height=STYLE['bar_width'], xerr=errors, **common)
        ax.set_yticks(x, labels)
        ax.invert_yaxis()
        ax.margins(x=.12)
        if np.all(values >= 0):
            ax.set_xlim(left=0)
        _value_axis(ax, True)
    else:
        result = ax.bar(x, values, width=STYLE['bar_width'], yerr=errors, **common)
        ax.set_xticks(x, labels)
        ax.margins(y=.12)
        if np.all(values >= 0):
            ax.set_ylim(bottom=0)
        ax.tick_params(axis='x', length=0)
    if highlight is not None:
        _bold_tick(ax.yaxis if horizontal else ax.xaxis, highlight)
    if value_format is not None:
        for i, (v, e) in enumerate(zip(values, err)):
            focus = i == highlight
            kw = dict(textcoords='offset points', fontsize=TYPE['label_pt'],
                      color=text_safe(BLUE) if focus else STYLE['text2'], fontweight='bold' if focus else 'normal')
            if horizontal:
                ax.annotate(format(v, value_format), (v + e, i), xytext=(4, 0), va='center', **kw)
            else:
                ax.annotate(format(v, value_format), (i, v + e), xytext=(0, 3), ha='center', va='bottom', **kw)
        if not value_axis:
            (ax.set_xticks if horizontal else ax.set_yticks)([])
            ax.grid(False)
    return result


def grouped_bars(ax, categories, series, *, errors=None):
    """series and optional errors map series names to one value per category."""
    x = np.arange(len(categories))
    width = STYLE['grouped_bar_width'] / len(series)
    for i, (label, values) in enumerate(series.items()):
        if len(values) != len(categories):
            raise ValueError('Each series needs one value per category.')
        ax.bar(x + (i - (len(series) - 1) / 2) * width, values, width, color=_color(i, None), label=label,
               edgecolor=STYLE['panel'], lw=STYLE['bar_separator'],
               yerr=None if errors is None else errors[label], error_kw=ERROR)
    ax.set_xticks(x, categories)
    ax.tick_params(axis='x', length=0)
    if all(np.all(np.asarray(v) >= 0) for v in series.values()):
        ax.set_ylim(bottom=0)
    ax.margins(y=.12)


def stacked_bars(ax, categories, series, *, ordered=False, labels='end', values=False, percent=False):
    """Stacked composition. Values are used as supplied and never renormalised.

    ordered=True uses a light-to-dark cobalt ramp for ordered components (for
    example none -> complete); otherwise categorical colours. labels='end'
    names components to the right of the plot, level with the last bar; labels='legend' uses the shared legend.
    values=True prints each segment of at least 8% of the axis range inside it.
    """
    x = np.arange(len(categories))
    bottom = np.zeros(len(categories))
    n = len(series)
    colors = ([SEQUENTIAL(v) for v in np.linspace(.18, 1, n)] if ordered else [_color(i, None) for i in range(n)])
    segments = []
    for c, (label, vals) in zip(colors, series.items()):
        vals = np.asarray(vals, dtype=float)
        if vals.shape != bottom.shape or np.any(vals < 0):
            raise ValueError('Stack values must be nonnegative, with one per category.')
        ax.bar(x, vals, STYLE['bar_width'] * .9, bottom=bottom, color=c, edgecolor=STYLE['panel'],
               lw=STYLE['stack_separator'], label=label if labels == 'legend' else '_' + label)
        segments.append((label, c, bottom.copy(), vals))
        bottom += vals
    ax.set_xticks(x, categories)
    ax.tick_params(axis='x', length=0)
    ax.set_ylim(bottom=0)
    if percent:
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    top = max(bottom.max(), ax.get_ylim()[1])
    end = []
    for label, c, base, vals in segments:
        if labels == 'end':
            end.append((x[-1], base[-1] + vals[-1] / 2, label, STYLE['ink']))
        if values:
            for xi, b, v in zip(x, base, vals):
                if v >= .08 * top:
                    ax.text(xi, b + v / 2, f'{v:.0%}' if percent else f'{v:g}', ha='center', va='center',
                            fontsize=TYPE['annotation_pt'], color=_text_on(c))
    if end:
        end_labels(ax, end)
    return bottom


def lollipop(ax, labels, values, *, highlight=None, value_format='.2f'):
    """Horizontal dot-and-stem chart: compact for ranked values and small multiples."""
    values = np.asarray(values, dtype=float)
    y = np.arange(len(labels))
    colors = [BLUE if i == highlight else STYLE['context'] for i in range(len(labels))] if highlight is not None \
        else [BLUE] * len(labels)
    ax.hlines(y, 0, values, color=colors, lw=1.4, zorder=2)
    ax.scatter(values, y, color=colors, s=34, zorder=3, edgecolor=STYLE['panel'], lw=STYLE['marker_edge'])
    if value_format:
        for i, v in enumerate(values):
            focus = i == highlight
            ax.annotate(format(v, value_format), (v, i), xytext=(6, 0), textcoords='offset points', va='center',
                        fontsize=TYPE['annotation_pt'], color=text_safe(BLUE) if focus else STYLE['text2'],
                        fontweight='bold' if focus else 'normal')
    ax.set_yticks(y, labels)
    if not ax.yaxis_inverted():
        ax.invert_yaxis()
    _value_axis(ax, True)
    if highlight is not None:
        _bold_tick(ax.yaxis, highlight)
    if np.all(values >= 0):
        ax.set_xlim(left=0)


# --------------------------------------------------------------------------
# Points, distributions and matrices
# --------------------------------------------------------------------------
def scatter(ax, x, y, label, *, index=0, color=None, marker=None, size=None, alpha=None):
    """Grouped points: colour plus marker shape, translucent with a thin white edge."""
    return ax.scatter(x, y, label=label, color=_color(index, color), marker=marker or MARKERS[index % len(MARKERS)],
                      s=size or STYLE['scatter_size'], alpha=STYLE['scatter_alpha'] if alpha is None else alpha,
                      edgecolor=STYLE['panel'], lw=.5, zorder=3)


def distribution(ax, groups, labels, *, colors=None, reference=None, jitter=.13, seed=0):
    """Every observation as a jittered point beneath a hollow box with a heavy median.

    Whiskers span 1.5 IQR; outliers are not drawn twice because every point is shown.
    """
    rng = np.random.default_rng(seed)
    colors = colors or [_color(i, None) for i in range(len(groups))]
    for i, (values, c) in enumerate(zip(groups, colors)):
        values = np.asarray(values, dtype=float)
        ax.scatter(i + rng.uniform(-jitter, jitter, len(values)), values, s=10, color=c, alpha=.55, lw=0, zorder=2)
    ink = STYLE['ink']
    ax.boxplot([np.asarray(g, dtype=float) for g in groups], positions=range(len(groups)), widths=.42,
               showfliers=False, patch_artist=True, boxprops=dict(facecolor='none', edgecolor=ink, lw=1),
               medianprops=dict(color=ink, lw=2), whiskerprops=dict(color=ink, lw=1), capprops=dict(lw=0), zorder=3)
    if reference is not None:
        reference_line(ax, reference)
    ax.set_xticks(range(len(groups)), labels)
    ax.set_xlim(-.6, len(groups) - .4)
    ax.tick_params(axis='x', length=0)


def heatmap(ax, data, row_labels, col_labels, *, vmin=None, vmax=None, diverging=None, annotate=True, fmt='.2f',
            compact=True, triangle=None, colorbar=True, colorbar_label=None):
    """Matrix with white cell gaps and optional value annotations.

    diverging=None picks the brick-cobalt diverging scale, centred at zero,
    when the data have both signs, and the cobalt sequential scale otherwise.
    triangle='lower' shows each pair of a symmetric matrix once.
    compact=True writes 0.40 as .40.
    """
    data = np.asarray(data, dtype=float)
    if diverging is None:
        diverging = np.nanmin(data) < 0 < np.nanmax(data)
    if diverging:
        limit = np.nanmax(np.abs(data)) if vmax is None else vmax
        vmin, vmax, cmap = -limit, limit, DIVERGING
    else:
        cmap = SEQUENTIAL
        vmin = np.nanmin(data) if vmin is None else vmin
        vmax = np.nanmax(data) if vmax is None else vmax
    shown = np.ma.array(data, mask=np.triu(np.ones_like(data, bool), 1) if triangle == 'lower' else None)
    mesh = ax.pcolormesh(shown, cmap=cmap, vmin=vmin, vmax=vmax, edgecolors=STYLE['panel'], lw=1.5)
    ax.set_aspect('equal')
    ax.invert_yaxis()
    ax.grid(False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    rotate = max(len(str(c)) for c in col_labels) > 3
    ax.set_xticks(np.arange(data.shape[1]) + .5, col_labels, rotation=45 if rotate else 0,
                  ha='right' if rotate else 'center', rotation_mode='anchor')
    ax.set_yticks(np.arange(data.shape[0]) + .5, row_labels)
    ax.tick_params(length=0)
    if annotate:
        norm = mpl.colors.Normalize(vmin, vmax)
        for i in range(data.shape[0]):
            for j in range(data.shape[1]):
                if np.ma.is_masked(shown[i, j]) or not np.isfinite(data[i, j]):
                    continue
                text = format(data[i, j], fmt)
                if compact:
                    text = text.replace('0.', '.', 1) if abs(data[i, j]) < 1 else text
                ax.text(j + .5, i + .5, text, ha='center', va='center', fontsize=7.5,
                        color=_text_on(cmap(norm(data[i, j]))))
    bar = None
    if colorbar:
        bar = ax.figure.colorbar(mesh, ax=ax, fraction=.04, pad=.03)
        bar.outline.set_visible(False)
        bar.ax.tick_params(length=0, labelsize=TYPE['tick_pt'], labelcolor=STYLE['text2'])
        if colorbar_label:
            bar.set_label(colorbar_label, fontsize=TYPE['axis_title_pt'], color=STYLE['text2'])
    return mesh, bar


def dot_plot(ax, categories, series, *, range_bar=True):
    """Compare several series across categories on one shared linear axis.

    A readable alternative to radar charts: one row per category, one marker
    shape and colour per series, and a light bar spanning the range.
    """
    y = np.arange(len(categories))
    values = np.array([np.asarray(v, dtype=float) for v in series.values()])
    if values.shape[1] != len(categories):
        raise ValueError('Each series needs one value per category.')
    if range_bar:
        ax.hlines(y, values.min(0), values.max(0), color=STYLE['grid'], lw=3, zorder=1)
    for i, (label, v) in enumerate(series.items()):
        ax.scatter(v, y, color=_color(i, None), marker=MARKERS[i % len(MARKERS)], s=38, zorder=3, label=label,
                   edgecolor=STYLE['panel'], lw=STYLE['marker_edge'])
    ax.set_yticks(y, categories)
    ax.invert_yaxis()
    ax.spines['bottom'].set_visible(False)
    ax.grid(False, axis='y')
    ax.grid(True, axis='x', color=STYLE['grid'], lw=STYLE['grid_width'])
    ax.tick_params(axis='x', length=0)
    ax.tick_params(axis='y', labelcolor=STYLE['ink'], labelsize=TYPE['label_pt'])


def radar(ax, categories, series, *, limits=(0, 100), ticks=(25, 50, 75, 100)):
    """Radar on a common numeric scale; no per-category normalisation is performed.

    Consider dot_plot() first: values are easier to read on one linear axis.
    """
    if ax.name != 'polar':
        raise ValueError("Create this figure with projection='polar'.")
    n = len(categories)
    theta = np.linspace(0, 2 * np.pi, n, endpoint=False)
    closed = np.r_[theta, theta[0]]
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_facecolor(STYLE['panel'])
    ax.spines['polar'].set_visible(False)
    ax.grid(color=STYLE['grid'], lw=.7, ls='-')
    ax.set_xticks(theta, categories, fontsize=TYPE['label_pt'], color=STYLE['ink'])
    ax.tick_params(axis='x', pad=6)
    ax.set_ylim(*limits)
    ax.set_yticks(ticks, [format(t, 'g') for t in ticks], fontsize=7.5, color=STYLE['text3'])
    ax.set_rlabel_position(180 / n)  # between the first two spokes, away from the data
    for i, (label, values) in enumerate(series.items()):
        values = np.asarray(values, dtype=float)
        if values.shape != theta.shape:
            raise ValueError('Each radar series needs one value per category.')
        c = _color(i, None)
        ax.plot(closed, np.r_[values, values[0]], color=c, lw=STYLE['line'], label=label)
        ax.fill(closed, np.r_[values, values[0]], color=c, alpha=STYLE['radar_alpha'])
