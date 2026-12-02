"""Publish the 16-figure R2 gallery from the verified exports.

Run render_reference_collection.py and render_article_context.py first. This
builder refuses stale settings, writes gallery.html, gallery.pdf, a manifest
and a source archive, and checks links, image sizes and R2 surfaces.
"""
from html import escape
from html.parser import HTMLParser
import json
import shutil
import zipfile
import pymupdf as fitz

from common import ROOT, OUT as SOURCE, FIGURES, SETTINGS, MINIMAL, STYLE, plots, check_settings

ARCHIVE = SOURCE / 'reference-figures-source.zip'
RECORDS = json.loads((SOURCE / 'data-and-sources.json').read_text())
BY_ID = {r['id']: r for r in RECORDS}
GROUPS = [
    ('references', 'Urban and template references', ['U1', 'U2', 'U3', 'T1', 'T2', 'T3']),
    ('emphasis', 'Cobalt-and-gray emphasis', ['H1', 'H2', 'H3', 'H4']),
    ('repository', 'Repository figures', ['P1', 'P2', 'M1', 'M2', 'M3', 'M4']),
]
R1_SURFACES = ('#d8e8f4', '#edf4f9')


def verify_inputs():
    check_settings()
    assert json.loads((SOURCE / 'selected-style.json').read_text()) == SETTINGS
    assert len(RECORDS) == 16 and {k for _, _, ids in GROUPS for k in ids} == set(BY_ID)
    for r in RECORDS:
        for ext in ('png', 'pdf', 'svg'):
            assert (FIGURES / f'{r["slug"]}.{ext}').is_file(), (r['id'], ext)


def gallery():
    sections, manifest = [], []
    for group, title, ids in GROUPS:
        cards = []
        for key in ids:
            r = BY_ID[key]
            with fitz.open(FIGURES / f'{r["slug"]}.pdf') as pdf:
                w, h = pdf[0].rect.width, pdf[0].rect.height
            base = 'reference-review/figures/' + r['slug']
            links = ' '.join(f'<a href="{base}.{e}" download>{e.upper()}</a>' for e in ('png', 'pdf', 'svg'))
            cards.append(f'''<section class="entry" id="{key}"><div class="meta"><span>{key} / {escape(r['title'])} / {w / 72:.2f} in wide / {r['panels']} panel(s)</span><nav>{links}</nav></div>
<div class="scroll"><img loading="lazy" src="{base}.svg" width="{w * 96 / 72:.4f}" height="{h * 96 / 72:.4f}" alt="{escape(r.get('alt', r['title']))}"></div></section>''')
            manifest.append(dict(id=key, group=group, title=r['title'], slug=r['slug'], native_size_pt=[w, h],
                                 css_size_px=[w * 96 / 72, h * 96 / 72], panels=r['panels'],
                                 files={e: f'{base}.{e}' for e in ('png', 'pdf', 'svg')}))
        sections.append(f'<section class="collection" id="{group}"><h2>{escape(title)} <span>{len(ids)} figures</span></h2>{"".join(cards)}</section>')
    mode = 'minimal: white surfaces; no figure titles, subtitles, sources or notes' if MINIMAL else \
        f'styled: white plot areas on a {STYLE["canvas"]} figure block'
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reference figures - R2</title><style>
*{{box-sizing:border-box}}body{{margin:0;color:{STYLE['ink']};background:#fff;font:11pt/1.5 Arial,sans-serif}}
main{{max-width:1344px;margin:0 auto;padding:36px 24px}}h1{{font-size:22pt;margin:8px 0 14px}}a{{color:{plots.BLUE}}}
nav{{display:flex;flex-wrap:wrap;gap:18px}}.collection{{margin:44px 0}}.collection>h2{{font-size:17pt}}.collection>h2>span{{font-size:10pt;color:{STYLE['text3']};font-weight:400;margin-left:12px}}
.entry{{margin:0 0 38px}}.meta{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin:0 0 10px;font-size:9pt;color:{STYLE['text3']}}}
.scroll{{overflow-x:auto}}img{{display:block;max-width:none;margin:0 auto}}
</style></head><body><main><header><h1>The 16 reference figures in the R2 style</h1>
<p>Six Urban and template references, four cobalt-and-gray emphasis examples and six repository figures, re-rendered with the plotting_resources helpers ({escape(mode)}). Original arrays, supplied uncertainties, axis scales and panel counts are preserved. Figures keep their native size: view at 100% zoom.</p>
<nav><a href="gallery.pdf">Combined PDF</a><a href="article-context/article-context.html">Article context</a><a href="article-context/all-16-figures-in-article-context.pdf">Article PDF</a><a href="reference-review/reference-figures-source.zip">Figures and source</a><a href="README.md">Style guide</a></nav></header>
{"".join(sections)}<footer><p>Sources are credited in each figure (styled mode) and in reference-review/data-and-sources.json. Synthetic examples are labelled.</p></footer></main></body></html>'''
    (ROOT / 'gallery.html').write_text(page)
    (ROOT / 'gallery-manifest.json').write_text(json.dumps(dict(
        style_id='R2', minimal=MINIMAL, figure_background='#FFFFFF' if MINIMAL else STYLE['canvas'],
        plot_background=STYLE['panel'], figure_count=16, panel_count=sum(m['panels'] for m in manifest),
        figures=manifest), indent=2) + '\n')
    return manifest


def archive():
    with zipfile.ZipFile(ARCHIVE, 'w', zipfile.ZIP_DEFLATED) as z:
        paths = [p for p in SOURCE.rglob('*') if p.is_file() and p.suffix != '.zip']
        paths += [ROOT / n for n in ('README.md', 'selected-style.json', 'data.json', 'gallery.html', 'gallery.pdf',
                                     'gallery-manifest.json', 'pyproject.toml', 'LICENSE',
                                     'emphasis-examples/data.json', 'urban-style-samples/data-and-sources.json',
                                     'urban-style-samples/sources/StyleGuideGraphs.xlsx',
                                     'upstream/figure_VIGIL/plot_concept.py', 'upstream/LICENSE')]
        paths += sorted(ROOT.glob('*.py'))
        for p in paths:
            z.write(p, 'reference-gallery/' + p.relative_to(ROOT).as_posix())


def verify_outputs(manifest):
    class Parser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links, self.images, self.ids = [], [], []

        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if 'id' in a:
                self.ids.append(a['id'])
            if tag == 'a':
                self.links.append(a.get('href', ''))
            if tag == 'img':
                self.images.append(a)

    p = Parser()
    p.feed((ROOT / 'gallery.html').read_text())
    assert len(p.images) == 16 and len(set(p.ids)) == len(p.ids)
    for href in p.links:
        if href.startswith('#'):
            assert href[1:] in p.ids
        elif not href.startswith('http'):
            assert (ROOT / href).is_file(), href
    surface = ('#FFFFFF' if MINIMAL else STYLE['canvas']).lower()
    for im, m in zip(p.images, manifest):
        assert im['src'] == m['files']['svg']
        svg = (ROOT / im['src']).read_text().lower()
        assert not any(c in svg for c in R1_SURFACES), (m['id'], 'R1 surface colour in SVG')
        assert surface in svg or (MINIMAL and '#ffffff' in svg), (m['id'], 'figure surface missing')
    assert (ROOT / 'gallery.pdf').read_bytes() == (SOURCE / 'reference-figures.pdf').read_bytes()
    with zipfile.ZipFile(ARCHIVE) as z:
        assert z.testzip() is None
        assert z.read('reference-gallery/gallery.html') == (ROOT / 'gallery.html').read_bytes()
    (ROOT / 'gallery-validation.json').write_text(json.dumps(dict(
        style_id='R2', minimal=MINIMAL, figures=16, panels=sum(m['panels'] for m in manifest), links_valid=True,
        all_three_export_formats=True, no_r1_surfaces=True, source_archive_verified=True), indent=2) + '\n')


def main():
    verify_inputs()
    shutil.copyfile(SOURCE / 'reference-figures.pdf', ROOT / 'gallery.pdf')
    manifest = gallery()
    archive()
    verify_outputs(manifest)
    print(f'Published gallery.html, gallery.pdf and the source archive: 16 figures / '
          f'{sum(m["panels"] for m in manifest)} panels.')


if __name__ == '__main__':
    main()
