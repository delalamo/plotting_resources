"""Place all sixteen R2 figures in a fictitious article at native scale.

Each complete figure export (styled: its pale-blue block with title, subtitle,
source and notes; minimal: the white chart only) is placed unscaled between
paragraphs of lorem ipsum prose, one figure per PDF page.
"""
import base64
import hashlib
import html
import json
import shutil
import matplotlib.pyplot as plt
import pymupdf as fitz

from common import OUT as SOURCE, FIGURES, MINIMAL, STYLE, plots, verify_pdf, close_all
from render_reference_collection import ORDER

ROOT = SOURCE.parent
OUT = ROOT / 'article-context'
TEMP = OUT / 'tmp'
PREVIEWS = OUT / 'previews'
BOOK = 'all-16-figures-in-article-context.pdf'
HTML = 'article-context.html'
PAGE_W = 14 * 72
BODY_W = 486  # the 6.75-inch text column, equal to the default figure width
BODY_X = (PAGE_W - BODY_W) / 2
TITLE = 'Reading patterns in a changing landscape'
PARAGRAPHS = [
    'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Integer dignissim, velit at tempor placerat, arcu lorem tincidunt sem, vitae fermentum nulla metus at sapien. Sed cursus lectus quis lacus interdum, non posuere enim facilisis. Donec vitae libero at massa commodo varius.',
    'Curabitur finibus neque vitae justo vestibulum, sit amet ultricies risus tincidunt. Mauris at mi sed purus molestie faucibus. Nam facilisis, justo et tincidunt aliquet, ligula massa volutpat urna, sed consequat sapien eros non velit. Aenean feugiat nibh vitae lorem dictum.',
    'Praesent blandit erat non diam porttitor, a luctus turpis posuere. Aliquam tempor ante id mauris dictum, vitae pellentesque nibh cursus. Etiam tincidunt dui in erat pulvinar, vitae gravida lorem fermentum. Phasellus non arcu velit. Nulla facilisi.',
    'Suspendisse potenti. Morbi in sem quis justo viverra congue. Nunc pulvinar purus vel mi sollicitudin, non placerat sapien rhoncus. Sed venenatis lectus nec quam pretium, at bibendum libero interdum. Quisque commodo magna a neque tempor, sed porttitor odio vestibulum.',
]


def wrap(text, size):
    from plotting_resources.layout import _wrap
    return _wrap(text, BODY_W, size)


def page(record, number):
    """One article page: heading and prose, the unscaled figure, more prose."""
    with fitz.open(FIGURES / f'{record["slug"]}.pdf') as chart:
        cw, ch = chart[0].rect.width, chart[0].rect.height
    blocks = []  # (text, size, bold, color, gap_before)
    if number == 1:
        blocks.append((TITLE, 22, True, STYLE['ink'], 0))
        blocks.append(('Editorial sample  |  2 December 2026', 9, False, STYLE['text3'], 10))
    else:
        blocks.append((f'Section {number}', 17, True, STYLE['ink'], 0))
    blocks.append((PARAGRAPHS[(number - 1) % 4], 11, False, STYLE['ink'], 12))
    after = [(PARAGRAPHS[(number + k) % 4], 11, False, STYLE['ink'], 12 if k else 0) for k in range(2)]

    def measure(items):
        f = plt.figure(figsize=(PAGE_W / 72, 4))
        total = 0
        for body, size, bold, _, gap in items:
            t = f.text(0, 1, wrap(body, size), fontsize=size, fontweight='bold' if bold else 'normal',
                       linespacing=1.45, va='top')
            f.canvas.draw()
            total += gap + t.get_window_extent(f.canvas.get_renderer()).height * 72 / f.dpi
        plt.close(f)
        return total

    top, gap = 54, 22
    chart_top = top + measure(blocks) + gap
    height = chart_top + ch + gap + measure(after) + 54
    f = plt.figure(figsize=(PAGE_W / 72, height / 72), facecolor='white')
    y = top
    for item in blocks + [None] + after:
        if item is None:
            y = chart_top + ch + gap
            continue
        body, size, bold, color, g = item
        y += g
        t = f.text(BODY_X / PAGE_W, 1 - y / height, wrap(body, size), fontsize=size, color=color,
                   fontweight='bold' if bold else 'normal', linespacing=1.45, va='top', ha='left')
        f.canvas.draw()
        y += t.get_window_extent(f.canvas.get_renderer()).height * 72 / f.dpi
    f.text(36 / PAGE_W, 1 - 24 / height, 'FIELD NOTES  /  FICTIONAL ARTICLE  /  R2 CONTEXT PROOF', fontsize=9,
           color=STYLE['text3'], va='top')
    f.text(36 / PAGE_W, 24 / height, 'Fictitious prose; figure data and source credits are retained.',
           fontsize=9, color=STYLE['text3'], va='bottom')
    path = TEMP / f'page-{number:02}.pdf'
    f.savefig(path, facecolor='white')
    plt.close(f)
    doc = fitz.open(path)
    x = (PAGE_W - cw) / 2
    rect = fitz.Rect(x, chart_top, x + cw, chart_top + ch)
    with fitz.open(FIGURES / f'{record["slug"]}.pdf') as chart:
        doc[0].show_pdf_page(rect, chart, 0)
    return doc, dict(figure_id=record['id'], native_chart_size_pt=[cw, ch], chart_rect=list(rect),
                     native_scale=1.0, figure_matches_text_width=abs(cw - BODY_W) < .01,
                     source_pdf_sha256=hashlib.sha256((FIGURES / f'{record["slug"]}.pdf').read_bytes()).hexdigest())


def article_html(records):
    chunks = []
    for i, r in enumerate(records, 1):
        with fitz.open(FIGURES / f'{r["slug"]}.pdf') as chart:
            w, h = [v * 96 / 72 for v in (chart[0].rect.width, chart[0].rect.height)]
        svg = base64.b64encode((FIGURES / f'{r["slug"]}.svg').read_bytes()).decode()
        alt = html.escape(r.get('alt', r['title']))
        after = ''.join(f'<p>{PARAGRAPHS[(i + k) % 4]}</p>' for k in range(2))
        chunks.append(f'''<section id="figure-{i}"><div class="reading"><h2>Section {i}</h2><p>{PARAGRAPHS[(i - 1) % 4]}</p></div>
<div class="figure-scroll"><img src="data:image/svg+xml;base64,{svg}" width="{w:.4f}" height="{h:.4f}" alt="{alt}"></div>
<div class="reading">{after}</div></section>''')
    contents = ''.join(f'<li><a href="#figure-{i}">{r["id"]}: {html.escape(r["title"])}</a></li>'
                       for i, r in enumerate(records, 1))
    (OUT / HTML).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Figures in article context - R2</title><style>
*{{box-sizing:border-box}}body{{margin:0;color:{STYLE['ink']};background:#fff;font:11pt/1.6 Arial,sans-serif}}
.reading{{width:648px;max-width:calc(100% - 48px);margin:0 auto}}h1{{font-size:22pt;line-height:1.2;margin:42px 0 16px}}
h2{{font-size:17pt;margin:30px 0 14px}}p{{margin:0 0 16px}}.figure-scroll{{overflow-x:auto;margin:22px auto;padding:0 24px;text-align:center}}
.figure-scroll img{{display:inline-block;max-width:none;height:auto}}a{{color:{plots.BLUE}}}.byline{{font-size:9pt;color:{STYLE['text3']}}}
</style></head><body><main><header class="reading"><h1>{TITLE}</h1><p class="byline">Editorial sample | 2 December 2026 |
<a href="{BOOK}">Sixteen-page PDF proof</a></p><details><summary>Jump to a figure</summary><ol>{contents}</ol></details></header>
{''.join(chunks)}</main><footer class="reading"><p class="byline">Fictitious prose; figure data and source credits are retained.
Figures are shown at native size: view at 100% zoom. Wide figures scroll on small screens.</p></footer></body></html>''')


def main():
    for p in [OUT, TEMP, PREVIEWS]:
        p.mkdir(parents=True, exist_ok=True)
    records = {r['id']: r for r in json.loads((SOURCE / 'data-and-sources.json').read_text())}
    records = [records[k] for k in ORDER]
    plots.apply_theme()
    book, audit = fitz.open(), []
    for i, r in enumerate(records, 1):
        doc, record = page(r, i)
        doc[0].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).save(PREVIEWS / f'page-{i:02}.png')
        book.insert_pdf(doc)
        doc.close()
        audit.append(record)
        print('Placed', r['id'], flush=True)
    book.set_metadata({'title': 'All 16 figures in article context - R2', 'author': 'Layout proof'})
    book.set_toc([[1, f'{i}. {r["id"]}: {r["title"]}', i] for i, r in enumerate(records, 1)])
    book.save(OUT / BOOK, garbage=4, deflate=True)
    book.close()
    with fitz.open(OUT / BOOK) as d:
        assert len(d) == len(records)
        for pg, record in zip(d, audit):
            for font in pg.get_fonts():
                assert d.extract_font(font[0])[-1], (record['figure_id'], font)
            # White article page outside the figure.
            assert pg.get_pixmap(clip=fitz.Rect(2, 2, 4, 4)).pixel(0, 0) == (255, 255, 255)
    verify_pdf(OUT / BOOK, 'article')
    shutil.rmtree(TEMP)
    article_html(records)
    (OUT / 'validation.json').write_text(json.dumps(dict(
        style_id='R2', minimal_mode=MINIMAL, figure_count=len(records), page_background='#FFFFFF',
        figure_background='#FFFFFF' if MINIMAL else STYLE['canvas'], plot_background=STYLE['panel'],
        charts_rescaled=False, pdf_fonts_embedded=True, figures=audit), indent=2) + '\n')
    close_all()
    print('Completed', OUT / BOOK, flush=True)


if __name__ == '__main__':
    main()
