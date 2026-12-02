"""Render all 16 reference figures in the R2 style and assemble one review PDF.

Every figure is drawn with plotting_resources helpers (figure, line,
emphasis_lines, bars, lollipop, stacked_bars, area, radar, panel_title, finish,
export). Original arrays and supplied uncertainties are asserted against the
plotted artists; text bounds, overlaps, surfaces, panel counts and PDF fonts
are checked. No check depends on exact figure heights.
"""
import hashlib
import json
import shutil
import numpy as np
import pymupdf as fitz

from common import (ROOT, OUT, FIGURES, DATA, EMPHASIS, URBAN, MINIMAL, SETTINGS, plots, equal, check_settings,
                    verify_pdf, close_all, save)
import render_urban_samples as urban
import render_multipanel_examples as mp

STYLE, TYPE = plots.STYLE, plots.TYPE
BOOK = 'reference-figures.pdf'
# Fixed R2 colours for the three post-training methods; the method of interest is cobalt.
METHOD_COLORS = {'VIGIL (Ours)': plots.BLUE, 'DPO': plots.BRICK, 'DA-DPO': plots.TEAL}


# --------------------------------------------------------------------------
# T1-T3: template references
# --------------------------------------------------------------------------
def posttraining_lines():
    """T1: three methods labelled at their ends, SFT-only as a dashed reference."""
    d = DATA['posttraining']
    f, axes = plots.figure()
    ax = axes[0, 0]
    for method, y in zip(d['methods'], d['results']):
        label = method.replace('(Ours)', '(ours)')
        handle = plots.line(ax, d['steps'], y, label, color=METHOD_COLORS[method], marker='o')
        assert equal(handle.get_ydata(), y)
    plots.reference_line(ax, d['results'][0][0], label='SFT only')
    ax.set(xlim=(-25, 825), ylim=(0, 65), xticks=d['steps'], yticks=[0, 20, 40, 60],
           xlabel='Post-training steps', ylabel='Performance')
    plots.end_labels(ax, bold={'VIGIL (ours)'})
    return f, d


def iedb_bars():
    """T2: AUROC ranked, ImmunoStruct highlighted, supplied SD as error bars."""
    d = DATA['comparison_IEDB']
    vals, err = np.array(d['mean'])[:, 0], np.array(d['std'])[:, 0]
    order = np.argsort(-vals, kind='stable')
    names = [d['methods'][i].replace('BigMHC$_\\text{retrained}$', 'BigMHC retrained') for i in order]
    f, axes = plots.figure(panel_height=2.9, grid='')
    ax = axes[0, 0]
    bars = plots.bars(ax, names, vals[order], errors=err[order], horizontal=True,
                      highlight=names.index('ImmunoStruct (ours)'), value_format='.3f', value_axis=False)
    assert equal([b.get_width() for b in bars], vals[order])
    ax.set_xlim(0, 1)
    data = dict(methods=names, mean=vals[order].tolist(), std=err[order].tolist(), metric='AUROC',
                original_order_indices=order.tolist(), values_unchanged=True)
    assert data == next(r for r in URBAN if r['id'] == 'T2')['data']
    return f, data


def emphasis(d, panel_height=None):
    """Cobalt focus against labelled solid-gray references (T3, H1-H4)."""
    f, axes = plots.figure(panel_height=panel_height)
    ax = axes[0, 0]
    refs = {r['name']: r['y'] for r in d['references']}
    focus = plots.emphasis_lines(ax, d['x'], d['focus']['y'], refs, focus_label=d['focus']['name'],
                                 markers=d['markers'])
    assert equal(focus.get_ydata(), d['focus']['y'])
    for line, y in zip(ax.lines, refs.values()):
        assert equal(line.get_ydata(), y)
    ax.set(xscale=d['xscale'], xlim=d['xlim'], ylim=d['ylim'], xlabel=d['xlabel'], ylabel=d['ylabel'])
    ax.set_xticks(d['xticks'])
    ax.set_yticks(d['yticks'])
    if d['xscale'] == 'log':
        ax.set_xticklabels([format(v, 'g') for v in d['xticks']])
        ax.minorticks_off()
    return f, d


def template_emphasis():
    d = next(x for x in EMPHASIS if x['id'] == 'H2')
    assert d == next(r for r in URBAN if r['id'] == 'T3')['data']
    return emphasis(d)


# --------------------------------------------------------------------------
# P1-P2: repository references
# --------------------------------------------------------------------------
LEVELS = {'POPE$_{Adv}$': [75, 80, 85, 91], 'MathVista': [30, 40, 50, 61], 'MMBench': [40, 55, 70, 85]}


def radar_chart():
    """P1: the original 12-spoke radar; each benchmark keeps its own radial scale."""
    d = DATA['radar']
    names = list(d['results'])
    bench = [n.split('\n')[1] for n in names]

    def radius(v, b):
        lo, hi = LEVELS[b][0], LEVELS[b][-1]
        return 45 + 45 * np.clip((v - lo) / (hi - lo), 0, 1)

    order = [2, 0, 1]  # VIGIL first so the method of interest is cobalt and leads the legend
    series = {d['methods'][m]: [radius(d['results'][n][m], b) for n, b in zip(names, bench)] for m in order}
    f, axes = plots.figure(projection='polar', panel_height=3.7)
    ax = axes[0, 0]
    plots.radar(ax, ['' for _ in names], series, limits=(45, 90), ticks=())
    for line in ax.lines:
        color = METHOD_COLORS[line.get_label()]
        line.set_color(color)
        line.set(marker='o', ms=STYLE['marker'] * .8, mfc=color, mec=STYLE['panel'], mew=STYLE['marker_edge'] * .7)
    for patch, method in zip(ax.patches, series):
        patch.set_facecolor(METHOD_COLORS[method])
    for line, rr in zip(ax.lines, series.values()):
        assert equal(line.get_ydata(), np.r_[rr, rr[0]])
    theta = np.linspace(0, 2 * np.pi, len(names), endpoint=False)
    closed = np.r_[theta, theta[0]]
    ax.set_yticks([])
    for k in (1, 2):  # per-benchmark rings; the outer ring is the frame
        rr = [radius(LEVELS[b][k], b) for b in bench]
        ax.plot(closed, np.r_[rr, rr[0]], color=STYLE['grid'], lw=STYLE['grid_width'], zorder=1)
    ax.plot(closed, np.full(len(closed), 90), color=STYLE['grid'], lw=STYLE['grid_width'], zorder=1)
    ax.grid(False, axis='y')
    for j in (1, 5, 9):  # one scale per benchmark, on the second spoke of its group
        for v in LEVELS[bench[j]][1:]:
            ax.text(theta[j], radius(v, bench[j]), str(v), fontsize=TYPE['annotation_pt'], color=STYLE['text3'],
                    ha='center', va='center', zorder=5,
                    bbox=dict(facecolor=STYLE['panel'], edgecolor='none', pad=.6))
    for a, name in zip(theta, names):
        s = np.sin(a)
        ha = 'left' if s > .3 else 'right' if s < -.3 else 'center'
        va = 'bottom' if np.cos(a) > .8 else 'top' if np.cos(a) < -.8 else 'center'
        ax.text(a, 95, name, ha=ha, va=va, fontsize=TYPE['annotation_pt'], color=STYLE['ink'],
                linespacing=1.2, clip_on=False)
    data = dict(source=d, benchmark_levels=LEVELS, normalized_radii=[series[d['methods'][m]] for m in range(3)])
    return f, data


def posttraining_legend():
    """P2: the categorical treatment, with a shared legend above the chart."""
    d = DATA['posttraining']
    f, axes = plots.figure()
    ax = axes[0, 0]
    order = [2, 0, 1]
    for m in order:
        handle = plots.line(ax, d['steps'], d['results'][m], d['methods'][m], color=METHOD_COLORS[d['methods'][m]],
                            marker='o')
        assert equal(handle.get_ydata(), d['results'][m])
    ax.axhline(d['results'][0][0], color=STYLE['context_dark'], lw=STYLE['baseline_width'], ls=(0, (3, 3)),
               zorder=1, label='SFT only')
    ax.set(xlim=(-25, 825), ylim=(0, 65), xticks=d['steps'], yticks=[0, 20, 40, 60],
           xlabel='Post-training steps', ylabel='Performance')
    return f, d


# --------------------------------------------------------------------------
# Specifications
# --------------------------------------------------------------------------
def urban_spec(key, builder, panels=1):
    r = next(x for x in URBAN if x['id'] == key)
    return dict(id=key, slug=r['slug'], group=r['group'], title=r['title'], subtitle=r['subtitle'],
                source=r['source'], notes=r['notes'], alt=r['alt'], panels=panels, builder=builder)


def focus_spec(d, title, height=None):
    synthetic = 'Synthetic illustrative data.' if d['synthetic'] else 'Original repository benchmark values.'
    return dict(id=d['id'], slug='focus-' + d['slug'], group='Emphasis reference', title=title,
                subtitle=d['subtitle'], source='Source: ' + d['origin'],
                notes='Notes: Cobalt identifies the focus; gray series are comparisons, each labelled. '
                      'Every source array is retained. ' + synthetic,
                panels=1, builder=lambda: emphasis(d, height))


H = {d['id']: d for d in EMPHASIS}
SPECS = [
    urban_spec('U1', lambda: urban.spending(WB)),
    urban_spec('U2', lambda: urban.poverty(WB)),
    urban_spec('U3', lambda: urban.home_equity(WB)),
    urban_spec('T1', posttraining_lines),
    urban_spec('T2', iedb_bars),
    urban_spec('T3', template_emphasis),
    focus_spec(H['H1'], 'Original Benchmark'),
    focus_spec(H['H2'], 'Learning Curves'),
    focus_spec(H['H3'], 'A Trajectory in Context', height=2.6),
    focus_spec(H['H4'], 'Crossing Response Curves'),
    dict(id='P1', slug='repository-radar', group='Repository reference',
         title='VIGIL Scores Highest on Every Model and Benchmark',
         subtitle='Three post-training methods on four models and three benchmarks; each benchmark keeps its own radial scale',
         source='Source: Chen Liu, figures4papers / figure_VIGIL/plot_comparison_radar.py. CC BY-NC 4.0.',
         notes='Notes: All 36 scores are preserved. POPE uses 75-91, MathVista 30-61 and MMBench 40-85, as in the '
               'original, so polygon areas are not comparable across benchmarks. R2 prefers a dot plot on one scale.',
         panels=1, builder=radar_chart),
    dict(id='P2', slug='repository-posttraining', group='Repository reference',
         title='Post-Training Performance with the R2 Categorical Palette',
         subtitle='Original five training steps, three methods and the SFT-only baseline',
         source='Source: Chen Liu, figures4papers / figure_VIGIL/plot_posttraining.py. CC BY-NC 4.0.',
         notes='Notes: All original values are retained. This is the legend treatment; T1 labels the same series '
               'directly and H1 shows cobalt-and-gray emphasis.',
         panels=1, builder=posttraining_legend),
] + [s | dict(group='Multi-panel repository reference') for s in mp.SPECS]
ORDER = [s['id'] for s in SPECS]
WB = None


def book(records):
    """One figure per page at native size, so type has the same size on every page at a given zoom."""
    doc = fitz.open()
    for r in records:
        with fitz.open(FIGURES / f'{r["slug"]}.pdf') as chart:
            w, h = chart[0].rect.width, chart[0].rect.height
            page = doc.new_page(width=w, height=h)
            page.show_pdf_page(page.rect, chart, 0)
    doc.set_metadata({'title': 'Reference figures - R2 style', 'author': 'Sources credited with each figure'})
    doc.set_toc([[1, f'{r["id"]} {r["title"]}', i + 1] for i, r in enumerate(records)])
    doc.save(OUT / BOOK, garbage=4, deflate=True)
    doc.close()


def main():
    global WB
    check_settings()
    if OUT.exists():
        shutil.rmtree(OUT)
    FIGURES.mkdir(parents=True)
    WB = urban.workbook_sheets()
    assert len(SPECS) == 16 and len(set(ORDER)) == 16
    records = []
    for spec in SPECS:
        f, values = spec['builder']()
        records.append(save(f, spec, values))
        close_all()
        print('Rendered', spec['id'], spec['slug'], flush=True)
    book(records)
    fonts = [verify_pdf(FIGURES / f'{r["slug"]}.pdf', r['id']) for r in records]
    digest = lambda p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
    (OUT / 'data-and-sources.json').write_text(json.dumps(records, indent=2, default=float) + '\n')
    (OUT / 'validation.json').write_text(json.dumps(dict(
        style_id=SETTINGS['style_id'], minimal=MINIMAL, figures=len(records),
        panels=sum(r['panels'] for r in records),
        checks=['plotted arrays equal source arrays', 'supplied uncertainties drawn unchanged',
                'text inside figure', 'no overlapping text', 'R2 surfaces and frames', 'panel counts',
                'embedded PDF fonts in R2 sizes'],
        fonts=fonts, source_data_sha256=digest('data.json'),
        emphasis_data_sha256=digest('emphasis-examples/data.json'),
        urban_workbook_sha256=digest('urban-style-samples/sources/StyleGuideGraphs.xlsx')), indent=2) + '\n')
    shutil.copyfile(ROOT / 'selected-style.json', OUT / 'selected-style.json')
    print('Complete:', OUT / BOOK, flush=True)


if __name__ == '__main__':
    main()
