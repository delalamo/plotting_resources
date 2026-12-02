"""Shared settings, inputs, export and validation for the R2 reference gallery.

The workspace (see ../_workspace.py) holds a copy of the live R2 settings as
selected-style.json, with rendering.minimal set for the requested mode. Every
figure is drawn with plotting_resources helpers; nothing here re-implements
style tokens. Checks are geometric and data-based, never exact heights, so
they hold across machines, fonts and Matplotlib versions.
"""
from pathlib import Path
import json
import os
import tempfile
import warnings

os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'plotting-resources-mpl'))
import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_hex, to_rgba
from matplotlib.text import Text
import pymupdf as fitz

warnings.filterwarnings('ignore', message='Arial is not installed')
import plotting_resources as plots

ROOT = Path(__file__).resolve().parent
SETTINGS = json.loads((ROOT / 'selected-style.json').read_text())
MINIMAL = bool(SETTINGS['rendering']['minimal'])
OUT = ROOT / 'reference-review'
FIGURES = OUT / 'figures'
DATA = json.loads((ROOT / 'data.json').read_text())
EMPHASIS = json.loads((ROOT / 'emphasis-examples/data.json').read_text())
URBAN = json.loads((ROOT / 'urban-style-samples/data-and-sources.json').read_text())
T, STYLE = plots.TYPE, plots.STYLE

# PDF text may only use the R2 sizes (plus Mathtext's 70% script reduction).
SIZES = {T[k] for k in T if k.endswith('_pt')}
SIZES |= {round(s * .7, 3) for s in SIZES}
FONTS = {'ArialMT', 'Arial-BoldMT', 'Arial-ItalicMT', 'LiberationSans', 'LiberationSans-Bold',
         'LiberationSans-Italic', 'Arimo', 'Arimo-Bold', 'Arimo-Italic',
         'STIXGeneral-Regular', 'STIXGeneral-Italic', 'STIXNonUnicode-Italic', 'DejaVuSans'}


def check_settings():
    """The workspace must carry the package's live settings, differing only in the mode flag."""
    live = json.loads(json.dumps(plots.SETTINGS))
    live['rendering']['minimal'] = MINIMAL
    assert SETTINGS == live, 'selected-style.json is not the live R2 settings; rerun render.py'
    assert SETTINGS['style_id'] == 'R2'


def equal(a, b):
    """Exact equality for data checks (arrays or nested lists)."""
    return np.array_equal(np.asarray(a, dtype=float), np.asarray(b, dtype=float))


def text_overlaps(f):
    """Pairs of visible text boxes that overlap by more than half a point."""
    f.canvas.draw()
    r = f.canvas.get_renderer()
    boxes = []
    for t in f.findobj(Text):
        if not t.get_visible() or not t.get_text().strip():
            continue
        if t.axes is not None and not t.axes.get_visible():
            continue
        b = Text.get_window_extent(t, r)
        if b.width < 1 or b.height < 1:
            continue
        boxes.append((t, b.padded(-.5 * f.dpi / 72)))
    drawn = _drawn_ticks(f)
    boxes = [(t, b) for t, b in boxes if t in drawn or not _is_tick(t)]
    return [(a.get_text(), c.get_text()) for i, (a, b) in enumerate(boxes) for c, d in boxes[i + 1:] if b.overlaps(d)]


def _is_tick(t):
    return t.axes is not None and any(t in (k.label1, k.label2) for axis in (t.axes.xaxis, t.axes.yaxis)
                                      for k in axis.get_major_ticks() + axis.get_minor_ticks())


def _drawn_ticks(f):
    drawn = set()
    for ax in f.axes:
        for axis in (ax.xaxis, ax.yaxis):
            lo, hi = sorted(axis.get_view_interval())
            tol = max(1, abs(hi - lo)) * 1e-9
            for k in axis.get_major_ticks() + axis.get_minor_ticks():
                if lo - tol <= k.get_loc() <= hi + tol:
                    drawn.update([k.label1, k.label2])
    return drawn


def check_style(f, spec):
    """R2 surfaces: canvas or white figure, white plot areas, no four-sided frames."""
    canvas = '#FFFFFF' if MINIMAL else STYLE['canvas']
    assert np.allclose(f.get_facecolor(), to_rgba(canvas)), (spec['id'], 'figure background')
    for ax in f.axes:
        if hasattr(ax, '_colorbar'):
            continue
        assert to_hex(ax.get_facecolor()).upper() == '#FFFFFF', (spec['id'], 'plot background')
        if ax.name == 'rectilinear':
            visible = [s for s, spine in ax.spines.items() if spine.get_visible()]
            assert len(visible) <= 1, (spec['id'], 'R2 axes show at most one baseline', visible)


def save(f, spec, values):
    """Finish, check and export one figure; return its manifest record."""
    plots.finish(f, title=spec['title'], subtitle=spec['subtitle'], source=spec['source'],
                 notes=spec['notes'], minimal=MINIMAL, **spec.get('finish', {}))
    overlaps = text_overlaps(f)
    assert not overlaps, (spec['id'], 'overlapping text', overlaps)
    check_style(f, spec)
    panels = sum(1 for ax in f.axes if not hasattr(ax, '_colorbar') and ax.get_visible())
    assert panels == spec['panels'], (spec['id'], 'panel count', panels, spec['panels'])
    size = f.get_size_inches().tolist()
    layout = dict(f._paper_layout)
    plots.export(f, FIGURES / spec['slug'])
    verify_pdf(FIGURES / f'{spec["slug"]}.pdf', spec['id'])
    record = {k: v for k, v in spec.items() if k not in ('builder', 'finish')}
    record.update(data=values, size_in=size, layout=layout)
    return record


def verify_pdf(path, label):
    """Embedded fonts, allowed faces and R2 sizes, and every span inside the page."""
    report = dict(file=path.name, fonts=set(), sizes=set())
    with fitz.open(path) as doc:
        for page in doc:
            for font in page.get_fonts():
                assert doc.extract_font(font[0])[-1], (label, 'font not embedded', font)
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines', []):
                    for span in line['spans']:
                        if not span['text'].strip():
                            continue
                        size = round(span['size'], 3)
                        report['sizes'].add(size)
                        report['fonts'].add(span['font'])
                        assert span['font'] in FONTS, (label, span['font'], span['text'])
                        if path.parent == FIGURES:
                            assert size in SIZES, (label, size, span['text'])
                        rect = fitz.Rect(span['bbox'])
                        assert rect.x0 >= -1 and rect.y0 >= -1 and rect.x1 <= page.rect.width + 1 \
                            and rect.y1 <= page.rect.height + 1, (label, 'text outside page', span['text'])
    return dict(file=report['file'], fonts=sorted(report['fonts']), sizes_pt=sorted(report['sizes']))


def close_all():
    plt.close('all')
