"""M1-M4: the four figures4papers multi-panel figures drawn with plotting_resources (R2).

All quantitative values come from data.json; the concept illustration runs the
upstream Gaussian and seed-42 manifold code without changing its geometry.
"""
import hashlib
import importlib.util
import string
import numpy as np
from matplotlib.collections import PathCollection
from matplotlib.colors import to_rgb, to_rgba
from matplotlib.text import Annotation, Text

from common import ROOT, DATA, plots, equal

STYLE, TYPE = plots.STYLE, plots.TYPE
ERROR = dict(fmt='none', ecolor=STYLE['axis'], elinewidth=STYLE['error'], capsize=0)


def letters(axes):
    return dict(zip(axes, string.ascii_lowercase))


def _shift_up(f, extra):
    """Add `extra` inches below the axes without changing any axes size."""
    w, h = f.get_size_inches()
    positions = [ax.get_position().frozen() for ax in f.axes]
    f.set_size_inches(w, h + extra)
    for ax, p in zip(f.axes, positions):
        ax.set_position([p.x0, (p.y0 * h + extra) / (h + extra), p.width, p.height * h / (h + extra)])


# --------------------------------------------------------------------------
# M1: IEDB, three metrics x nine methods -> lollipop small multiples
# --------------------------------------------------------------------------
def iedb():
    d = DATA['comparison_IEDB']
    means, sd = np.array(d['mean']), np.array(d['std'])
    names = [n.replace('BigMHC$_\\text{retrained}$', 'BigMHC retrained') for n in d['methods']]
    focus = names.index('ImmunoStruct (ours)')
    f, axes = plots.figure(1, 3, sharey=True, panel_height=2.6, grid='')
    for j, (ax, metric) in enumerate(zip(axes[0], d['metrics'])):
        plots.lollipop(ax, names, means[:, j], highlight=focus, value_format=None)
        bars = ax.errorbar(means[:, j], np.arange(len(names)), xerr=sd[:, j], zorder=2.5, **ERROR)
        segments = bars.lines[2][0].get_segments()
        assert np.allclose([s[:, 0] for s in segments], np.column_stack([means[:, j] - sd[:, j], means[:, j] + sd[:, j]]))
        dots = next(c for c in ax.collections if isinstance(c, PathCollection))
        assert equal(dots.get_offsets()[:, 0], means[:, j])
        for i, (v, e) in enumerate(zip(means[:, j], sd[:, j])):
            bold = i == focus
            ax.annotate(f'{v:.3f}', (v + e, i), xytext=(4, 0), textcoords='offset points', va='center',
                        fontsize=TYPE['annotation_pt'], fontweight='bold' if bold else 'normal',
                        color=plots.text_safe(plots.BLUE) if bold else STYLE['text2'])
        ax.set_xlim(0, 1.2)
        ax.set_xticks([0, .5, 1], ['0', '0.5', '1'])
        plots.panel_title(ax, metric, string.ascii_lowercase[j])
    return f, dict(layout='1 x 3', methods=d['methods'], metrics=d['metrics'], mean=d['mean'], std=d['std'],
                   focus=d['methods'][focus], common_x_limits=[0, 1.2],
                   adaptation='Lollipop small multiples replace nine-colour bars: ImmunoStruct in cobalt, the other '
                              'eight methods in gray. Horizontal lines show the supplied standard deviations.')


# --------------------------------------------------------------------------
# M2: brute-force composition, 2 x 4 panels of seven stacked bars
# --------------------------------------------------------------------------
SUBTYPES = ['Only model brute force', 'Only human brute force', 'Neither brute force', 'Both brute force']


def composition():
    models = DATA['brute_force_math']['methods']
    f, axes = plots.figure(2, 4, width=9.5, sharex=True, sharey=True, panel_height=1.65)
    arrays = []
    for row, key in enumerate(('brute_force_math', 'brute_force_logic')):
        d = DATA[key]
        assert d['methods'] == models
        for col, prompt in enumerate(d['prompts']):
            ax = axes[row, col]
            values = np.array(d['result'][prompt])
            series = {name: values[:, k] for k, name in enumerate(SUBTYPES)}
            totals = plots.stacked_bars(ax, [str(i + 1) for i in range(len(models))], series, labels='legend')
            assert np.allclose(totals, values.sum(1), rtol=0, atol=1e-12)
            for k, container in enumerate(ax.containers):
                # Bar heights are stored as (bottom + height) - bottom: equal to within float rounding.
                assert np.allclose([p.get_height() for p in container], values[:, k], rtol=0, atol=1e-12)
            # 'Neither' is the context, not a category to compare: gray.
            for patch in ax.containers[2]:
                patch.set_facecolor(STYLE['context'])
            for x, (m, h) in enumerate(values[:, :2]):
                ax.text(x, m + h + .025, f'{m:.3f}'.replace('0.', '.', 1), ha='center', va='bottom',
                        fontsize=TYPE['annotation_pt'], color=STYLE['ink'])
            ax.set(ylim=(0, 1.035), yticks=[0, .25, .5, .75, 1])
            ax.set_yticklabels(['0', '0.25', '0.50', '0.75', '1.00'])
            plots.panel_title(ax, prompt.replace('Prompt', 'prompt'), string.ascii_lowercase[row * 4 + col])
            if col == 0:
                ax.set_ylabel(('Math' if row == 0 else 'Logic') + ' probability')
            arrays.append(values)
    _shift_up(f, .22)
    key = '   '.join(f'{i + 1}  {m}' for i, m in enumerate(models))
    first, second = '   '.join(key.split('   ')[:4]), '   '.join(key.split('   ')[4:])
    left = axes[1, 0].get_position().x0
    f.text(left, .04 / f.get_figheight(), f'Models:  {first}\n{second}', ha='left', va='bottom',
           fontsize=TYPE['annotation_pt'], color=STYLE['text2'], linespacing=1.4)
    return f, dict(layout='2 x 4', models=models, subtypes=SUBTYPES, segment_count=int(sum(a.size for a in arrays)),
                   minimum_stack_total=float(min(a.sum(1).min() for a in arrays)),
                   maximum_stack_total=float(max(a.sum(1).max() for a in arrays)),
                   results={k: DATA[k]['result'] for k in ('brute_force_math', 'brute_force_logic')},
                   adaptation='Four R2 colours encode the brute-force category (gray for neither); models are '
                              'numbered on the x-axis with a key, replacing seven model colours and hatching.')


# --------------------------------------------------------------------------
# M3: conditional distributions and the upstream manifold illustration
# --------------------------------------------------------------------------
def geometry(ax):
    parts = [np.asarray(line.get_xydata(), float).tobytes() for line in ax.lines]
    for c in ax.collections:
        if isinstance(c, PathCollection):
            parts.append(np.asarray(c.get_offsets(), float).tobytes())
        else:
            parts.extend(np.asarray(p.vertices, float).tobytes() for p in c.get_paths())
    return hashlib.sha256(b''.join(parts)).hexdigest()


def concept():
    spec = importlib.util.spec_from_file_location('upstream_concept', ROOT / 'upstream/figure_VIGIL/plot_concept.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    f, axes = plots.figure(1, 2, width=9.5, panel_height=2.6, grid='y')
    left, right = axes[0]
    # Give the schematic more width; both panels keep their top and bottom edges.
    pl, pr = left.get_position(), right.get_position()
    total = pr.x1 - pl.x0
    gap = pr.x0 - pl.x1
    split = pl.x0 + (total - gap) * .4
    left.set_position([pl.x0, pl.y0, split - pl.x0, pl.height])
    right.set_position([split + gap, pr.y0, pr.x1 - split - gap, pr.height])

    x = np.linspace(0, 1, 1000)
    values = [module._gauss(x, .30, .07), .30 * module._gauss(x, .30, .12) + .22, module._gauss(x, .72, .07)]
    labels = [r'$P(y\mid x_t)$', r'$P(y\mid x_v^{\emptyset},x_t)$', r'$P(y\mid x_v,x_t)$']
    for y, color, label in zip(values, [STYLE['context_dark'], plots.BRICK, plots.BLUE], labels):
        handle = plots.area(left, x, y, label, color=color)
        assert equal(handle.get_ydata(), y)
    star = .72
    lo, hi = np.interp(star, x, values[1]), np.interp(star, x, values[2])
    left.vlines(star, 0, 1, lw=STYLE['baseline_width'], ls=(0, (2, 2)), color=STYLE['context_dark'], zorder=1)
    left.annotate('', xy=(star, hi), xytext=(star, lo),
                  arrowprops=dict(arrowstyle='<->', color=STYLE['ink'], lw=STYLE['error'], shrinkA=0, shrinkB=0))
    left.text(star + .1, (lo + hi) / 2, 'VIG', fontsize=TYPE['label_pt'], va='center', color=STYLE['ink'])
    left.set(xlim=(0, 1.05), ylim=(0, 1.08), xticks=[0, .5, 1], xticklabels=['-1', '0', '1'],
             yticks=[0, .2, .4, .6, .8, 1], xlabel='Answer space (arbitrary units)', ylabel='Probability')
    plots.panel_title(left, 'Conditional distributions', 'a')

    module.plot_manifold(right)
    before = geometry(right)
    mapping = {'#2E74B5': plots.BLUE, '#1f77b4': plots.BLUE, '#6F6F6F': STYLE['context_dark'],
               '#6b7280': STYLE['context_dark'], '#D62728': plots.BRICK, '#000000': STYLE['ink']}

    def recolor(color):
        v = np.array(to_rgba(color))
        for a, b in mapping.items():
            if np.allclose(v[:3], to_rgb(a)):
                return (*to_rgb(b), v[3])
        return v

    for ln in right.lines:
        ln.set_color(recolor(ln.get_color()))
        ln.set_linewidth(STYLE['line'] if len(ln.get_xdata()) > 2 else STYLE['error'])
        ln.set_markersize(min(STYLE['marker'], ln.get_markersize() * .55))
        if ln.get_marker() == 'o':
            ln.set_markeredgecolor(STYLE['panel'])
            ln.set_markeredgewidth(STYLE['marker_edge'] * .6)
    for c in right.collections:
        for get, put in ((c.get_facecolors, c.set_facecolors), (c.get_edgecolors, c.set_edgecolors)):
            colors = get()
            if len(colors):
                put([recolor(v) for v in colors])
        c.set_linewidths(np.minimum(STYLE['grid_width'] * 1.2, np.array(c.get_linewidths()) * .4))
        if isinstance(c, PathCollection):
            c.set_sizes(c.get_sizes() * .2)
    for t in right.texts:
        t.set_fontsize(TYPE['annotation_pt'])
        t.set_fontweight('normal')
        t.set_color(STYLE['text2'])
        if t.get_bbox_patch():
            t.get_bbox_patch().set_facecolor(STYLE['panel'])
            t.get_bbox_patch().set_boxstyle('square', pad=.15)
        if isinstance(t, Annotation) and t.arrow_patch:
            t.arrow_patch.set_color(STYLE['axis'])
            t.arrow_patch.set_linewidth(STYLE['error'])
            t.arrow_patch.set_mutation_scale(7)
    xmin, xmax = right.get_xlim()
    right.set_xlim(xmin - .8, xmax + 2.0)
    for t in right.texts:
        s = t.get_text()
        corner = {'Multimodal': (.02, .97, 'top'), '$z_\\text{mm}': (.02, .865, 'top'),
                  'Textual': (.02, .03, 'bottom'), '$z_\\text{t}': (.02, .135, 'bottom')}
        for prefix, (px, py, va) in corner.items():
            if s.startswith(prefix):
                t.set_transform(right.transAxes)
                t.set_position((px, py))
                t.set_va(va)
        if s in ('grounded', 'prior-dominated'):
            t.set_x(right.get_xlim()[1] - .3)
            t.set_ha('right')
    right.set_axis_on()
    right.set_facecolor(STYLE['panel'])
    right.grid(False)
    for spine in right.spines.values():
        spine.set_visible(False)
    right.set_xticks([])
    right.set_yticks([])
    plots.panel_title(right, 'Illustrative representation space', 'b')
    assert before == geometry(right)
    return f, dict(layout='1 x 2', distribution_points=3000, manifold_seed=42, manifold_points=5200,
                   source_manifold_geometry_sha256=before, geometry_preserved=True,
                   adaptation='Recoloured to R2 (cobalt, brick, gray) with R2 type; curves, point coordinates '
                              'and trajectories are unchanged.')


# --------------------------------------------------------------------------
# M4: cumulative publication trends, two rows on one count scale
# --------------------------------------------------------------------------
def _place_events(ax, events, curves):
    """Greedy, collision-free placement of release labels; each arrow keeps its true date."""
    f = ax.figure
    f.canvas.draw()
    r = f.canvas.get_renderer()
    box_ax = ax.get_window_extent(r)
    xs = np.linspace(*ax.get_xlim(), 400)
    pts = np.vstack([ax.transData.transform(np.column_stack([xs, np.interp(xs, np.arange(len(c)), c)]))
                     for c in curves])
    placed = []
    for t in sorted(events, key=lambda t: t.xy[0]):
        x0, y0 = t.xy
        best = None
        for dy in (14, 28, 42, 56, 70, 84, -16, -30, -44, -58):
            for dx in (0, -1, 1, -2, 2, -3, 3, -4, 4):
                t.set_position((x0 + dx, y0 + dy))
                b = Text.get_window_extent(t, r).padded(2)
                inside = box_ax.x0 <= b.x0 and b.x1 <= box_ax.x1 and box_ax.y0 <= b.y0 and b.y1 <= box_ax.y1
                if not inside or any(b.overlaps(p) for p in placed):
                    continue
                if np.any((pts[:, 0] >= b.x0) & (pts[:, 0] <= b.x1) & (pts[:, 1] >= b.y0) & (pts[:, 1] <= b.y1)):
                    continue
                cost = abs(dy) + 6 * abs(dx) + (40 if dy < 0 else 0)
                if best is None or cost < best[0]:
                    best = (cost, x0 + dx, y0 + dy, b)
        if best is None:
            raise ValueError(('No space for release label', t.get_text()))
        t.set_position(best[1:3])
        placed.append(best[3])


def trends():
    d = DATA['trends']
    monthly = np.array(d['pub_by_month'])
    cumulative = np.cumsum(monthly, axis=1)
    count = monthly.shape[1]
    months = [f'{2022 + (10 + i) // 12}-{(10 + i) % 12 + 1:02}' for i in range(count)]
    x = np.arange(count)
    f, axes = plots.figure(2, 1, sharex=True, sharey=True, panel_height=2.0)
    shown, skipped = [], []
    for row, key in enumerate(('dates_llm', 'dates_vlm')):
        ax = axes[row, 0]
        method, evaluation = cumulative[row * 2], cumulative[row * 2 + 1]
        for y, color, name in [(evaluation, plots.BRICK, 'Evaluation / application'),
                               (method, plots.BLUE, 'Methodological contribution')]:
            handle = plots.area(ax, x, y, name, color=color)
            assert equal(handle.get_ydata(), y)
        plots.end_labels(ax, [(x[-1], evaluation[-1], str(evaluation[-1]), plots.BRICK),
                              (x[-1], method[-1], str(method[-1]), plots.BLUE)], min_gap_pt=10)
        ax.set(xlim=(-.5, count - .5), ylim=(0, 125), yticks=[0, 25, 50, 75, 100, 125])
        ticks = list(range(2, count, 6))
        ax.set_xticks(ticks, [months[i] for i in ticks])
        ax.set_ylabel('Cumulative count')
        if row == 1:
            ax.set_xlabel('Month')
        plots.panel_title(ax, 'Text-only' if row == 0 else 'Multimodal', 'ab'[row])
        events = []
        for date, label in d[key].items():
            if date in months:
                i = months.index(date)
                events.append(ax.annotate(label.replace('*', ''), xy=(i, evaluation[i]), xytext=(i, evaluation[i]),
                                          ha='center', va='bottom', fontsize=TYPE['annotation_pt'],
                                          color=STYLE['text2'], linespacing=1.1,
                                          arrowprops=dict(arrowstyle='-', color=STYLE['context_dark'],
                                                          lw=STYLE['grid_width'], shrinkA=1, shrinkB=1.5)))
                shown.append(dict(group=key, date=date, label=label.replace('*', ''), index=i, value=int(evaluation[i])))
            else:
                skipped.append(dict(group=key, date=date, label=label,
                                    reason='Not an exact date in the source month vector'))
        _place_events(ax, events, [evaluation, method])
    return f, dict(layout='2 x 1', months=months, monthly=monthly.tolist(), cumulative=cumulative.tolist(),
                   common_y_limits=[0, 125], events_shown=shown, events_omitted_as_in_source=skipped,
                   adaptation='Both rows share a 0-125 count scale; event dates follow the source code.')


SPECS = [
    dict(id='M1', slug='iedb-three-metrics', title='ImmunoStruct Leads on All Three IEDB Metrics',
         subtitle='Mean score of nine methods on three metrics; lines show the supplied standard deviation',
         source='Source: Chen Liu, figures4papers / figure_ImmunoStruct/raw_data.py. CC BY-NC 4.0.',
         notes='Notes: AUROC, AUPRC and mean PPVn retain all original means and standard deviations. All panels '
               'start at zero and share one scale. Cobalt marks the method of interest; gray methods are comparisons.',
         panels=3, builder=iedb),
    dict(id='M2', slug='brute-force-eight-panels', title='Brute-Force Composition Across Prompts and Tasks',
         subtitle='Probability of each brute-force category for seven models, four prompts, math and logic',
         source='Source: Chen Liu, figures4papers / figure_Brainteaser/plot_brute_force.py. CC BY-NC 4.0.',
         notes='Notes: Numbers above each bar give the only-model brute-force probability (cobalt segment). '
               'Stack totals of 0.999-1.001 reflect source rounding and are not normalised. '
               'A documented wide exception: eight panels of seven labelled bars.',
         panels=8, builder=composition, finish=dict(legend_cols=4)),
    dict(id='M3', slug='concept-two-panels', title='Conditional Distributions and Representation Space',
         subtitle='Original conceptual curves and seed-42 manifold illustration',
         source='Source: Chen Liu, figures4papers / figure_VIGIL/plot_concept.py. CC BY-NC 4.0.',
         notes='Notes: Both panels are illustrative, not measurements. The original curves, point coordinates and '
               'trajectories are retained; colours, type and annotation placement are restyled. '
               'A documented wide exception for the annotated schematic.',
         panels=2, builder=concept),
    dict(id='M4', slug='publication-trends-two-panels', title='Publication Trends in Text-Only and Multimodal Work',
         subtitle='Cumulative publication counts from the repository, November 2022-July 2025',
         source='Source: Chen Liu, figures4papers / figure_ophthal_review/plot_trend.py. CC BY-NC 4.0.',
         notes='Notes: Both panels share one count scale. All monthly counts are retained. Release annotations follow '
               'the effective dates and labels in the source code.',
         panels=2, builder=trends),
]
