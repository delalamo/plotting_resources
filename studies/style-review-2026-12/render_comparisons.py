"""Render side-by-side comparisons: current R1 library vs the proposed R2 revision.

Run from the repository root after ``pip install -e '.[examples]' colorspacious``:

    python studies/style-review-2026-12/render_comparisons.py

The left image of every pair is drawn with the unmodified ``plotting_resources``
package. Chart types the library has no helper for (scatter, heatmap,
distribution) use the library theme plus Matplotlib defaults, which is what a
user of the current templates gets. All data are synthetic and seeded.

If Arial is not installed, the metric-compatible Liberation Sans is registered
under the name Arial so that both sides render with identical glyph widths.
"""
from pathlib import Path
import dataclasses
import os
import sys
import tempfile

os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'paper-plotting-mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / 'comparisons'
WORK = Path(tempfile.gettempdir()) / 'style-review-work'


def _alias_arial():
    try:
        fm.findfont(fm.FontProperties(family='Arial'), fallback_to_default=False)
        return
    except ValueError:
        pass
    extra = [dataclasses.replace(e, name='Arial') for e in fm.fontManager.ttflist if e.name == 'Liberation Sans']
    if not extra:
        sys.exit('Install Arial or Liberation Sans to render the comparisons.')
    fm.fontManager.ttflist.extend(extra)
    fm.fontManager._findfont_cached.cache_clear()
    print('Arial not installed: using metric-compatible Liberation Sans under the name Arial.')


_alias_arial()
sys.path.insert(0, str(HERE))
import plotting_resources as ps            # noqa: E402
import proposed_style as P                 # noqa: E402

RNG = np.random.default_rng(20261202)
SRC = 'Source: Synthetic data generated for this style review.'


# --------------------------------------------------------------------------
# Sample data
# --------------------------------------------------------------------------
EPOCHS = np.arange(1, 13)


def _curve(final, rate, start=48):
    return start + (final - start) * (1 - np.exp(-rate * EPOCHS))


LEARN = {'Contrastive': _curve(86, .38), 'Supervised': _curve(80, .30), 'Self-training': _curve(74, .22)}
LEARN_SD = {k: 1.2 + 2.2 * np.exp(-.25 * EPOCHS) for k in LEARN}

STEPS = np.arange(0, 9)
FOCUS = 41 + 37 * (1 - np.exp(-.42 * STEPS))
REFS = {'Baseline A': 43 + 26 * (1 - np.exp(-.35 * STEPS)),
        'Baseline B': 39 + 44 * (1 - np.exp(-.30 * STEPS)),
        'Baseline C': 40 + 32 * (1 - np.exp(-.50 * STEPS)),
        'Baseline D': 38 + 21 * (1 - np.exp(-.40 * STEPS)),
        'Baseline E': 42 + 30 * (1 - np.exp(-.25 * STEPS))}

DATASETS = ['CIFAR-10', 'SVHN', 'STL-10', 'Tiny ImageNet']
GROUPED = {'Ours': [.91, .95, .84, .62], 'Baseline': [.88, .93, .79, .55], 'Ablation': [.85, .94, .76, .49]}
GROUPED_ERR = {'Ours': [.01, .006, .015, .02], 'Baseline': [.012, .008, .02, .025], 'Ablation': [.014, .007, .018, .03]}

RANK_LABELS = ['kNN', 'Logistic', 'Random forest', 'SVM-RBF', 'XGBoost', 'MLP', 'CNN', 'Transformer', 'Ours']
RANK = np.array([.612, .655, .701, .694, .742, .731, .778, .801, .846])
RANK_ERR = np.array([.014, .011, .012, .016, .009, .013, .010, .008, .006])
_order = np.argsort(-RANK)
RANK_LABELS = [RANK_LABELS[i] for i in _order]
RANK, RANK_ERR = RANK[_order], RANK_ERR[_order]

CONDITIONS = ['Control', 'Low dose', 'Mid dose', 'High dose', 'Combination']
_raw = np.array([[.40, .28, .17, .10, .05], [.31, .30, .20, .12, .07], [.22, .27, .25, .16, .10],
                 [.14, .21, .27, .23, .15], [.08, .15, .24, .29, .24]])
OUTCOMES = ['No response', 'Minimal', 'Partial', 'Major', 'Complete']
STACK = {name: _raw[:, i] for i, name in enumerate(OUTCOMES)}

GROUPS = ['Kinases', 'GPCRs', 'Proteases']
SCATTER = {}
for g, (n, s) in zip(GROUPS, [(70, .45), (60, .7), (55, .9)]):
    obs = RNG.uniform(4.5, 9.5, n)
    SCATTER[g] = (obs, obs + RNG.normal(0, s, n) - .15 * (obs - 7))

FEATURES = ['Age', 'BMI', 'SBP', 'DBP', 'LDL', 'HDL', 'HbA1c', 'eGFR']
_lat = RNG.normal(size=(400, 3))
_load = np.array([[.6, .1, .2], [.5, .6, 0], [.7, .4, 0], [.5, .5, 0], [.2, .6, .1], [-.1, -.6, .1],
                  [.3, .7, 0], [-.7, -.1, .3]])
CORR = np.corrcoef((_lat @ _load.T + RNG.normal(0, .6, (400, 8))).T)

DIST_GROUPS = ['Wild type', 'Mutant A', 'Mutant B', 'Double mutant']
DIST = [RNG.normal(m, s, 36) for m, s in [(1.0, .18), (1.32, .25), (.82, .2), (1.55, .38)]]

BENCH = ['Recall@10', 'nDCG@10', 'MRR']
BENCH_METHODS = ['BM25', 'DPR', 'ColBERT', 'Contriever', 'Ours']
BENCH_VALUES = {'Recall@10': [.52, .61, .68, .64, .74], 'nDCG@10': [.38, .44, .51, .47, .58],
                'MRR': [.33, .41, .46, .43, .52]}

YEARS = np.arange(2016, 2026)
AREA = {'Methods papers': np.cumsum([2, 3, 4, 6, 9, 11, 15, 19, 24, 28]),
        'Application papers': np.cumsum([1, 1, 2, 4, 7, 12, 18, 27, 38, 49])}

RADAR_AXES = ['Accuracy', 'Robustness', 'Calibration', 'Speed', 'Memory', 'Fairness']
RADAR = {'Model A': [88, 62, 74, 55, 60, 70], 'Model B': [81, 78, 66, 72, 68, 64], 'Model C': [74, 70, 80, 85, 82, 76]}


# --------------------------------------------------------------------------
# Utilities
# --------------------------------------------------------------------------
def current_export(f, name, **captions):
    return ps.export(f, WORK / 'current' / name, formats=('png',), **captions)['png']


def proposed_export(f, name, **captions):
    return P.export(f, WORK / 'proposed' / name, formats=('png',), **captions)['png']


def _font(size, bold=False):
    path = fm.findfont(fm.FontProperties(family='Arial', weight='bold' if bold else 'normal'))
    return ImageFont.truetype(path, size)


def stitch(name, images, headers, scale=.55):
    """Place the PNGs side by side under short headers, on a white sheet."""
    ims = [Image.open(p).convert('RGB') for p in images]
    ims = [im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS) for im in ims]
    gap, head, margin = 50, 80, 40
    w = sum(im.width for im in ims) + gap * (len(ims) - 1) + 2 * margin
    h = max(im.height for im in ims) + head + margin
    sheet = Image.new('RGB', (w, h), 'white')
    draw = ImageDraw.Draw(sheet)
    x = margin
    for im, (label, colour) in zip(ims, headers):
        draw.text((x, 22), label, font=_font(34, True), fill=colour)
        sheet.paste(im, (x, head))
        x += im.width + gap
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / f'{name}.png'
    sheet.save(target, optimize=True)
    print('wrote', target.relative_to(HERE.parents[1]))
    return target


CUR = ('Current (R1)', '#7A7770')
NEW = ('Proposed (R2)', '#1D5591')


def fresh(fn):
    """Reset rcParams so neither style leaks settings into the other."""
    mpl.rcdefaults()
    return fn()


def pair(name, current_fn, proposed_fn):
    stitch(name, [fresh(current_fn), fresh(proposed_fn)], [CUR, NEW])


# --------------------------------------------------------------------------
# 1. Line chart with uncertainty bands
# --------------------------------------------------------------------------
LINE_CAP = dict(title='Contrastive pre-training converges highest',
                subtitle='Validation accuracy (%), mean of five seeds; bands show ±1 SD', source=SRC)


def lines_current():
    f, axes = ps.figure(grid='xy')
    ax = axes[0, 0]
    for i, (k, y) in enumerate(LEARN.items()):
        ps.line(ax, EPOCHS, y, k, index=i)
        ax.fill_between(EPOCHS, y - LEARN_SD[k], y + LEARN_SD[k], color=ps.COLORS[i], alpha=ps.STYLE['fill_alpha'] * 2)
    ax.set(xlabel='Epoch', ylabel='Accuracy (%)', ylim=(40, 92), xticks=EPOCHS)
    return current_export(f, 'lines', **LINE_CAP)


def lines_proposed():
    f, axes = P.figure()
    ax = axes[0, 0]
    entries = []
    for c, (k, y) in zip(P.PALETTE, LEARN.items()):
        P.band(ax, EPOCHS, y - LEARN_SD[k], y + LEARN_SD[k], c)
        P.line(ax, EPOCHS, y, k, color=c)
        entries.append((EPOCHS[-1], y[-1], k, c))
    ax.set(xlabel='Epoch', ylim=(40, 92), xticks=EPOCHS, xlim=(.7, 12.3))
    P.ylabel_top(ax, 'Accuracy (%)')
    P.end_labels(ax, entries)
    return proposed_export(f, 'lines', **LINE_CAP)


# --------------------------------------------------------------------------
# 2. Emphasis: one series against references
# --------------------------------------------------------------------------
EMPH_CAP = dict(title='Our method is competitive, not dominant',
                subtitle='Benchmark score by fine-tuning step; five published baselines for context', source=SRC)


def emphasis_current():
    f, axes = ps.figure(grid='xy')
    ax = axes[0, 0]
    ps.emphasis_lines(ax, STEPS, FOCUS, REFS, focus_label='Our method')
    ax.set(xlabel='Fine-tuning step', ylabel='Score', ylim=(30, 90))
    return current_export(f, 'emphasis', **EMPH_CAP)


def emphasis_proposed():
    f, axes = P.figure()
    ax = axes[0, 0]
    entries = []
    for k, y in REFS.items():
        P.line(ax, STEPS, y, color=P.CONTEXT, lw=1.1, zorder=2)
        entries.append((STEPS[-1], y[-1], k, P.CONTEXT_DARK))
    P.line(ax, STEPS, FOCUS, color=P.COBALT, lw=2.4, marker='o', zorder=4)
    entries.append((STEPS[-1], FOCUS[-1], 'Our method', P.COBALT))
    ax.set(xlabel='Fine-tuning step', ylim=(30, 90), xlim=(-.2, 8.2))
    P.ylabel_top(ax, 'Score')
    P.end_labels(ax, entries, min_gap_pt=10.5)
    for t in ax.texts:
        if t.get_text() == 'Our method':
            t.set_fontweight('bold')
    return proposed_export(f, 'emphasis', **EMPH_CAP)


# --------------------------------------------------------------------------
# 3. Grouped bars with error bars
# --------------------------------------------------------------------------
GROUP_CAP = dict(title='Gains are largest on the hardest dataset',
                 subtitle='Top-1 accuracy, mean ± SD over five seeds', source=SRC)


def grouped_current():
    f, axes = ps.figure()
    ax = axes[0, 0]
    ps.grouped_bars(ax, DATASETS, GROUPED, errors=GROUPED_ERR)
    ax.set(ylabel='Accuracy', ylim=(0, 1))
    return current_export(f, 'grouped', **GROUP_CAP)


def grouped_proposed():
    f, axes = P.figure()
    ax = axes[0, 0]
    x = np.arange(len(DATASETS))
    n = len(GROUPED)
    w = .8 / n
    for i, (c, (k, v)) in enumerate(zip(P.PALETTE, GROUPED.items())):
        ax.bar(x + (i - (n - 1) / 2) * w, v, w, color=c, label=k, edgecolor=P.PANEL, lw=1.2,
               yerr=GROUPED_ERR[k], error_kw=P.ERROR)
    ax.set_xticks(x, DATASETS)
    ax.set(ylim=(0, 1))
    P.ylabel_top(ax, 'Accuracy')
    P.top_legend(ax).set_bbox_to_anchor((1, 1.02))
    ax.get_legend()._loc = 4  # lower right, so it does not meet the axis title
    return proposed_export(f, 'grouped', **GROUP_CAP)


# --------------------------------------------------------------------------
# 4. Ranked horizontal bars
# --------------------------------------------------------------------------
RANK_CAP = dict(title='Our model ranks first on held-out AUROC',
                subtitle='Area under the ROC curve, mean ± SD over five folds', source=SRC)


def ranked_current():
    f, axes = ps.figure(panel_height=2.8, grid='x')
    ax = axes[0, 0]
    ps.bars(ax, RANK_LABELS, RANK, errors=RANK_ERR, horizontal=True, highlight=RANK_LABELS.index('Ours'),
            value_format='.3f')
    ax.set(xlabel='AUROC', xlim=(0, 1))
    return current_export(f, 'ranked', **RANK_CAP)


def ranked_proposed():
    f, axes = P.figure(panel_height=2.8, grid='', baseline=False)
    ax = axes[0, 0]
    y = np.arange(len(RANK_LABELS))
    colors = [P.COBALT if k == 'Ours' else P.CONTEXT for k in RANK_LABELS]
    ax.barh(y, RANK, .72, color=colors, xerr=RANK_ERR, error_kw=P.ERROR | dict(capsize=0))
    ax.set_yticks(y, RANK_LABELS)
    ax.invert_yaxis()
    ax.set(xlim=(0, 1), xticks=[])
    ax.axvline(0, color=P.AXIS, lw=.8)
    for yi, v, e, k in zip(y, RANK, RANK_ERR, RANK_LABELS):
        ax.annotate(f'{v:.3f}', (v + e, yi), xytext=(4, 0), textcoords='offset points', va='center',
                    fontsize=P.SIZES['label'], color=P.COBALT if k == 'Ours' else P.TEXT2,
                    fontweight='bold' if k == 'Ours' else 'normal')
    for t in ax.get_yticklabels():
        if t.get_text() == 'Ours':
            t.set_fontweight('bold')
            t.set_color(P.INK)
    return proposed_export(f, 'ranked', **RANK_CAP)


# --------------------------------------------------------------------------
# 5. Stacked composition
# --------------------------------------------------------------------------
STACK_CAP = dict(title='Complete responses rise with dose',
                 subtitle='Share of patients by best response, per treatment arm', source=SRC)


def stacked_current():
    f, axes = ps.figure()
    ax = axes[0, 0]
    ps.stacked_bars(ax, CONDITIONS, STACK)
    ax.set(ylabel='Share of patients', ylim=(0, 1))
    return current_export(f, 'stacked', legend_cols=3, **STACK_CAP)


def stacked_proposed():
    f, axes = P.figure()
    ax = axes[0, 0]
    x = np.arange(len(CONDITIONS))
    bottom = np.zeros(len(CONDITIONS))
    # ordered scale: one hue family, light to dark, so order is readable at a glance
    seq = [P.SEQUENTIAL(v) for v in np.linspace(.18, 1, len(OUTCOMES))]
    for c, (k, v) in zip(seq, STACK.items()):
        ax.bar(x, v, .62, bottom=bottom, color=c, edgecolor=P.PANEL, lw=1)
        mid = bottom[-1] + v[-1] / 2
        ax.annotate(k, (x[-1] + .31, mid), xytext=(6, 0), textcoords='offset points', va='center',
                    fontsize=P.SIZES['label'], color=P.INK)
        for xi, b, vi in zip(x, bottom, v):
            if vi >= .1:
                dark = np.mean(mpl.colors.to_rgb(c)) < .55
                ax.text(xi, b + vi / 2, f'{vi:.0%}', ha='center', va='center', fontsize=8,
                        color='white' if dark else P.INK)
        bottom += v
    ax.set_xticks(x, CONDITIONS)
    ax.set(ylim=(0, 1), yticks=[0, .25, .5, .75, 1])
    ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(1, decimals=0))
    ax.grid(False)
    P.ylabel_top(ax, 'Share of patients')
    return proposed_export(f, 'stacked', **STACK_CAP)


# --------------------------------------------------------------------------
# 6. Scatter by group
# --------------------------------------------------------------------------
SCAT_CAP = dict(title='Predictions track measured affinity across target classes',
                subtitle='Predicted vs measured pKd for 185 held-out complexes; dashed line is y = x', source=SRC)


def scatter_current():
    f, axes = ps.figure(panel_height=3.2, width=4.6, grid='xy')
    ax = axes[0, 0]
    for i, (g, (xv, yv)) in enumerate(SCATTER.items()):
        ax.scatter(xv, yv, label=g, color=ps.COLORS[i], s=12)
    ax.plot([4, 10], [4, 10], color=ps.STYLE['ink'], lw=.65, ls='--')
    ax.set(xlabel='Measured pKd', ylabel='Predicted pKd', xlim=(4, 10), ylim=(3, 11))
    return current_export(f, 'scatter', **SCAT_CAP)


def scatter_proposed():
    f, axes = P.figure(panel_height=3.2, width=4.6, grid='xy', baseline=False)
    ax = axes[0, 0]
    ax.plot([4, 10], [4, 10], color=P.CONTEXT_DARK, lw=.9, ls=(0, (4, 3)), zorder=1)
    markers = ['o', 's', '^']
    for c, m, (g, (xv, yv)) in zip(P.PALETTE, markers, SCATTER.items()):
        ax.scatter(xv, yv, label=g, color=c, s=18, marker=m, alpha=.8, edgecolor=P.PANEL, lw=.5, zorder=3)
    ax.set(xlabel='Measured pKd', xlim=(4, 10), ylim=(3, 11))
    ax.grid(True, axis='x', color=P.GRID, lw=.6)
    P.ylabel_top(ax, 'Predicted pKd')
    ax.legend(loc='upper left', handletextpad=.2, borderaxespad=.6, markerscale=1.3)
    return proposed_export(f, 'scatter', **SCAT_CAP)


# --------------------------------------------------------------------------
# 7. Correlation heatmap
# --------------------------------------------------------------------------
HEAT_CAP = dict(title='Metabolic markers cluster together',
                subtitle='Pearson correlation between clinical features, n = 400', source=SRC)


def heatmap_current():
    f, axes = ps.figure(panel_height=3.2, width=4.6, grid='')
    ax = axes[0, 0]
    im = ax.imshow(CORR, vmin=-1, vmax=1)
    ax.set_xticks(range(8), FEATURES, rotation=45, ha='right')
    ax.set_yticks(range(8), FEATURES)
    f.colorbar(im, ax=ax, fraction=.046, pad=.04)
    return current_export(f, 'heatmap', **HEAT_CAP)


def heatmap_proposed():
    f, axes = P.figure(panel_height=3.2, width=4.6, grid='', baseline=False)
    ax = axes[0, 0]
    mask = np.triu(np.ones_like(CORR, bool), 1)
    data = np.ma.array(CORR, mask=mask)
    im = ax.pcolormesh(data, cmap=P.DIVERGING, vmin=-1, vmax=1, edgecolors=P.PANEL, lw=1.5)
    ax.set_aspect('equal')
    ax.invert_yaxis()
    ax.set_xticks(np.arange(8) + .5, FEATURES, rotation=45, ha='right', rotation_mode='anchor')
    ax.set_yticks(np.arange(8) + .5, FEATURES)
    ax.tick_params(length=0)
    for i in range(8):
        for j in range(i + 1):
            v = CORR[i, j]
            ax.text(j + .5, i + .5, '1' if i == j else f'{v:.2f}'.replace('0.', '.'), ha='center', va='center',
                    fontsize=7.5, color='white' if abs(v) > .55 else P.INK)
    cb = f.colorbar(im, ax=ax, fraction=.04, pad=.03, ticks=[-1, -.5, 0, .5, 1])
    cb.outline.set_visible(False)
    cb.ax.tick_params(length=0, labelsize=P.SIZES['tick'], labelcolor=P.TEXT2)
    return proposed_export(f, 'heatmap', **HEAT_CAP)


# --------------------------------------------------------------------------
# 8. Distributions
# --------------------------------------------------------------------------
DIST_CAP = dict(title='The double mutant is the most variable',
                subtitle='Relative expression per replicate (n = 36 each); box shows median and IQR', source=SRC)


def dist_current():
    f, axes = ps.figure()
    ax = axes[0, 0]
    ax.boxplot(DIST, tick_labels=DIST_GROUPS)
    ax.set(ylabel='Relative expression')
    return current_export(f, 'distribution', **DIST_CAP)


def dist_proposed():
    f, axes = P.figure()
    ax = axes[0, 0]
    colors = [P.CONTEXT_DARK, P.COBALT, P.BRICK, P.SAFFRON]
    for i, (d, c) in enumerate(zip(DIST, colors)):
        jitter = RNG.uniform(-.13, .13, len(d))
        ax.scatter(i + jitter, d, s=10, color=c, alpha=.55, lw=0, zorder=2)
    ax.boxplot(DIST, positions=range(4), widths=.42, showfliers=False, patch_artist=True,
               boxprops=dict(facecolor='none', edgecolor=P.INK, lw=1),
               medianprops=dict(color=P.INK, lw=2), whiskerprops=dict(color=P.INK, lw=1),
               capprops=dict(lw=0), zorder=3)
    ax.axhline(1, color=P.CONTEXT_DARK, lw=.8, ls=(0, (3, 3)), zorder=1)
    ax.set_xticks(range(4), DIST_GROUPS)
    ax.set(xlim=(-.6, 3.6))
    ax.tick_params(axis='x', length=0)
    P.ylabel_top(ax, 'Relative expression')
    return proposed_export(f, 'distribution', **DIST_CAP)


# --------------------------------------------------------------------------
# 9. Small multiples
# --------------------------------------------------------------------------
MULTI_CAP = dict(title='Our retriever leads on every metric',
                 subtitle='Retrieval quality on the test split, three metrics', source=SRC)


def multi_current():
    f, axes = ps.figure(1, 3, sharey=True, panel_height=1.9, grid='y')
    for i, (ax, m) in enumerate(zip(axes.flat, BENCH)):
        x = np.arange(len(BENCH_METHODS))
        bars = ax.bar(x, BENCH_VALUES[m], ps.STYLE['bar_width'], color=ps.COLORS[:5], edgecolor=ps.STYLE['ink'],
                      lw=ps.STYLE['bar_edge'], label=BENCH_METHODS)
        for b, label in zip(bars, BENCH_METHODS):
            b.set_label(label)
        ax.set_xticks([])
        ps.panel_title(ax, m, 'ABC'[i])
        ax.set_ylim(0, .8)
    axes[0, 0].set_ylabel('Score')
    return current_export(f, 'small-multiples', **MULTI_CAP)


def multi_proposed():
    f, axes = P.figure(1, 3, sharey=True, panel_height=1.9, grid='x', baseline=False, xgap=.3)
    y = np.arange(len(BENCH_METHODS))
    for i, (ax, m) in enumerate(zip(axes.flat, BENCH)):
        v = BENCH_VALUES[m]
        colors = [P.COBALT if k == 'Ours' else P.CONTEXT for k in BENCH_METHODS]
        ax.hlines(y, 0, v, color=colors, lw=1.4)
        ax.scatter(v, y, color=colors, s=34, zorder=3, edgecolor=P.PANEL, lw=.8)
        for yi, vi, k in zip(y, v, BENCH_METHODS):
            ax.annotate(f'{vi:.2f}', (vi, yi), xytext=(6, 0), textcoords='offset points', va='center',
                        fontsize=8, color=P.COBALT if k == 'Ours' else P.TEXT2,
                        fontweight='bold' if k == 'Ours' else 'normal')
        ax.set(xlim=(0, .92), xticks=[0, .2, .4, .6, .8], xticklabels=['0', '.2', '.4', '.6', '.8'])
        ax.set_yticks(y, BENCH_METHODS)
        ax.axvline(0, color=P.AXIS, lw=.8)
        P.panel_title(ax, m, 'abc'[i])
    axes[0, 0].invert_yaxis()
    for t in axes[0, 0].get_yticklabels():
        if t.get_text() == 'Ours':
            t.set_fontweight('bold')
            t.set_color(P.INK)
    return proposed_export(f, 'small-multiples', **MULTI_CAP)


# --------------------------------------------------------------------------
# 10. Cumulative area
# --------------------------------------------------------------------------
AREA_CAP = dict(title='Application papers overtook methods papers in 2023',
                subtitle='Cumulative publications by type', source=SRC)


def area_current():
    f, axes = ps.figure()
    ax = axes[0, 0]
    ps.area(ax, YEARS, AREA['Application papers'], 'Application papers', index=1)
    ps.area(ax, YEARS, AREA['Methods papers'], 'Methods papers', index=0)
    ax.set(xlabel='Year', ylabel='Cumulative count', ylim=(0, 200), xticks=YEARS)
    return current_export(f, 'area', **AREA_CAP)


def area_proposed():
    f, axes = P.figure()
    ax = axes[0, 0]
    entries = []
    for c, (k, y) in zip([P.COBALT, P.BRICK], AREA.items()):
        ax.fill_between(YEARS, 0, y, color=c, alpha=.10, lw=0)
        P.line(ax, YEARS, y, color=c)
        entries.append((YEARS[-1], y[-1], k, c))
    ax.set(ylim=(0, 200), xticks=YEARS, xlim=(2015.7, 2025.3))
    cross = 2022.6
    ax.axvline(cross, color=P.CONTEXT, lw=.8, ls=(0, (3, 3)), zorder=1)
    ax.annotate('Crossover, 2022–23', (cross, 185), xytext=(4, 0), textcoords='offset points', fontsize=8, color=P.TEXT2,
                va='center')
    P.ylabel_top(ax, 'Cumulative papers')
    P.end_labels(ax, entries)
    return proposed_export(f, 'area', **AREA_CAP)


# --------------------------------------------------------------------------
# 11. Radar vs a cleaner radar vs a dot plot
# --------------------------------------------------------------------------
RADAR_CAP = dict(title='Each model trades accuracy for something else',
                 subtitle='Six evaluation dimensions on a common 0–100 scale', source=SRC)


def radar_current():
    f, axes = ps.figure(projection='polar', panel_height=3.0, width=4.6)
    ps.radar(axes[0, 0], RADAR_AXES, RADAR)
    return current_export(f, 'radar', **RADAR_CAP)


def radar_proposed():
    f, axes = P.figure(projection='polar', panel_height=3.0, width=4.6)
    ax = axes[0, 0]
    n = len(RADAR_AXES)
    theta = np.linspace(0, 2 * np.pi, n, endpoint=False)
    closed = np.r_[theta, theta[0]]
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_facecolor(P.PANEL)
    ax.spines['polar'].set_visible(False)
    ax.grid(color=P.GRID, lw=.7, ls='-')
    ax.set_xticks(theta, RADAR_AXES, fontsize=P.SIZES['label'], color=P.INK)
    ax.tick_params(axis='x', pad=6)
    ax.set_ylim(0, 100)
    ax.set_yticks([25, 50, 75, 100], ['25', '50', '75', '100'], fontsize=7.5, color=P.TEXT3)
    ax.set_rlabel_position(360 / n / 2)  # between the first two spokes, away from the data
    for c, (k, v) in zip(P.PALETTE, RADAR.items()):
        v = np.r_[v, v[0]]
        ax.plot(closed, v, color=c, lw=1.75, label=k)
        ax.fill(closed, v, color=c, alpha=.07)
    ax.legend(loc='upper left', bbox_to_anchor=(1.02, 1.0), borderaxespad=0)
    return proposed_export(f, 'radar', **RADAR_CAP)


def radar_dotplot():
    f, axes = P.figure(panel_height=3.0, width=4.6, grid='x', baseline=False)
    ax = axes[0, 0]
    y = np.arange(len(RADAR_AXES))
    vals = np.array(list(RADAR.values()))
    ax.hlines(y, vals.min(0), vals.max(0), color=P.GRID, lw=3, zorder=1)
    for c, m, (k, v) in zip(P.PALETTE, ['o', 's', '^'], RADAR.items()):
        ax.scatter(v, y, color=c, marker=m, s=38, zorder=3, label=k, edgecolor=P.PANEL, lw=.8)
    ax.set_yticks(y, RADAR_AXES)
    ax.invert_yaxis()
    ax.set(xlim=(40, 100), xlabel='Score (0–100)')
    ax.tick_params(axis='y', labelcolor=P.INK, labelsize=P.SIZES['label'])
    P.top_legend(ax, handletextpad=.1)
    return proposed_export(f, 'radar-dotplot', **(RADAR_CAP | dict(subtitle='Same data as a dot plot: values read off one shared axis')))


# --------------------------------------------------------------------------
# 12. Palette sheet
# --------------------------------------------------------------------------
def palette_sheet():
    from colorspacious import cspace_convert

    def sim(hexes, cvd):
        rgb = np.array([mpl.colors.to_rgb(h) for h in hexes])
        if cvd == 'Grayscale':
            j = cspace_convert(rgb, 'sRGB1', 'JCh')[:, 0] / 100
            return np.repeat(j[:, None], 3, 1).clip(0, 1)
        if cvd is None:
            return rgb
        key = {'Deuteranopia': 'deuteranomaly', 'Protanopia': 'protanomaly', 'Tritanopia': 'tritanomaly'}[cvd]
        return np.clip(cspace_convert(rgb, {'name': 'sRGB1+CVD', 'cvd_type': key, 'severity': 100}, 'sRGB1'), 0, 1)

    cur = ps.STYLE['palette']['colors']
    rows = [None, 'Deuteranopia', 'Protanopia', 'Tritanopia', 'Grayscale']
    mpl.rcdefaults()
    plt.rcParams.update({'font.family': 'Arial', 'font.size': 9})
    f, axes = plt.subplots(1, 2, figsize=(10, 3.6))
    f.patch.set_facecolor('white')
    for ax, pal, bg, name in [(axes[0], cur, ps.STYLE['panel'], 'Current R1 on plot background #D8E8F4'),
                              (axes[1], P.PALETTE, P.PANEL, 'Proposed R2 on white plot area')]:
        ax.set_xlim(-1.9, len(pal))
        ax.set_ylim(len(rows) + .2, -1.1)
        ax.axis('off')
        ax.add_patch(plt.Rectangle((-.1, -.1), len(pal) + .1, len(rows) + .1, color=bg, zorder=0))
        ax.set_title(name, loc='left', fontweight='bold', fontsize=10)
        for r, cvd in enumerate(rows):
            ax.text(-.25, r + .4, cvd or 'Normal vision', ha='right', va='center', fontsize=8.5)
            for i, c in enumerate(sim(pal, cvd)):
                ax.add_patch(plt.Rectangle((i + .05, r + .1), .55, .6, color=c, zorder=1))
                ax.plot([i + .65, i + .92], [r + .4, r + .4], color=c, lw=2, solid_capstyle='butt', zorder=1)
        for i, h in enumerate(pal):
            ax.text(i + .45, -.3 - .32 * (i % 2), h, ha='center', fontsize=7.5, family='monospace')
            ax.text(i + .45, len(rows) + .05, f'{P.contrast(h, bg):.1f}:1', ha='center', va='top', fontsize=7.5,
                    color='#B9413A' if P.contrast(h, bg) < 3 else '#333333')
    f.text(.01, .02, 'Bottom row: WCAG contrast against the plot background (red < 3:1). '
           'Squares show fills; short strokes show 2 pt lines.', fontsize=8, color='#555')
    target = WORK / 'palette.png'
    target.parent.mkdir(parents=True, exist_ok=True)
    f.savefig(target, dpi=200, facecolor='white', bbox_inches='tight', pad_inches=.15)
    plt.close(f)
    OUT.mkdir(parents=True, exist_ok=True)
    Image.open(target).save(OUT / '00-palette.png', optimize=True)
    print('wrote comparisons/00-palette.png')


def main():
    palette_sheet()
    pair('01-lines', lines_current, lines_proposed)
    pair('02-emphasis', emphasis_current, emphasis_proposed)
    pair('03-grouped-bars', grouped_current, grouped_proposed)
    pair('04-ranked-bars', ranked_current, ranked_proposed)
    pair('05-stacked', stacked_current, stacked_proposed)
    pair('06-scatter', scatter_current, scatter_proposed)
    pair('07-heatmap', heatmap_current, heatmap_proposed)
    pair('08-distribution', dist_current, dist_proposed)
    pair('09-small-multiples', multi_current, multi_proposed)
    pair('10-area', area_current, area_proposed)
    stitch('11-radar', [fresh(radar_current), fresh(radar_proposed), fresh(radar_dotplot)],
           [CUR, ('Proposed: cleaner radar', NEW[1]), ('Proposed: dot-plot alternative', NEW[1])], scale=.5)


if __name__ == '__main__':
    only = set(sys.argv[1:])
    if only:
        for name in only:
            globals()[name]()
    else:
        main()
