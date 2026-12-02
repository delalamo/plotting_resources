"""U1-U3: Urban Institute example data drawn with plotting_resources (R2).

Values are read from the Urban Institute's public StyleGuideGraphs.xlsx
workbook, kept in urban-style-samples/sources/, and checked against the
recorded arrays in urban-style-samples/data-and-sources.json.
"""
import zipfile
import xml.etree.ElementTree as ET
import numpy as np
from matplotlib.ticker import FuncFormatter

from common import ROOT, URBAN, plots, equal

WORKBOOK = ROOT / 'urban-style-samples/sources/StyleGuideGraphs.xlsx'
NS = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
REL = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'


def workbook_sheets():
    """Cell values by sheet name, read with the standard library only."""
    result = {}
    with zipfile.ZipFile(WORKBOOK) as z:
        strings = [''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        paths = {e.get('Id'): e.get('Target') for e in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        for sheet in ET.fromstring(z.read('xl/workbook.xml')).find('s:sheets', NS):
            cells = {}
            for c in ET.fromstring(z.read('xl/' + paths[sheet.get(REL)])).findall('.//s:c', NS):
                v = c.find('s:v', NS)
                if v is not None:
                    cells[c.get('r')] = strings[int(v.text)] if c.get('t') == 's' else float(v.text)
            result[sheet.get('name')] = cells
    return result


def record(key):
    return next(r for r in URBAN if r['id'] == key)


def spending(wb):
    """U1: ranked horizontal bars, education in cobalt, direct values and no value axis."""
    d = wb['BarChart']
    labels = [d[f'A{i}'] for i in range(3, 12)]
    values = (np.array([d[f'B{i}'] for i in range(3, 12)]) * 100).tolist()
    display = [s.replace('Elementary and second education', 'Elementary and secondary education') for s in labels]
    f, axes = plots.figure(panel_height=2.9, grid='')
    ax = axes[0, 0]
    bars = plots.bars(ax, display, values, horizontal=True, highlight=1, value_format='.1f', value_axis=False)
    assert equal([b.get_width() for b in bars], values)
    for t in ax.texts:
        t.set_text(t.get_text() + '%')
    data = dict(labels=labels, values=values, unit='percent')
    assert data == record('U1')['data']
    return f, data


def poverty(wb):
    """U2: grouped bars from zero with a legend above and direct values."""
    d = wb['PairedBarChart']
    groups = [d[f'A{i}'] for i in range(4, 8)]
    depleted = (np.array([d[f'B{i}'] for i in range(4, 8)]) * 100).tolist()
    paid = (np.array([d[f'C{i}'] for i in range(4, 8)]) * 100).tolist()
    f, axes = plots.figure(grid='')
    ax = axes[0, 0]
    series = {'Trust fund depleted': depleted, 'Scheduled benefits paid': paid}
    plots.grouped_bars(ax, groups, series)
    # Brick for the adverse scenario, cobalt for the baseline scenario.
    for container, color in zip(ax.containers, [plots.BRICK, plots.BLUE]):
        for patch in container:
            patch.set_facecolor(color)
    width = plots.STYLE['grouped_bar_width'] / 2
    for k, (color, values) in enumerate(zip([plots.BRICK, plots.BLUE], series.values())):
        assert equal([p.get_height() for p in ax.containers[k]], values)
        for i, v in enumerate(values):
            ax.annotate(f'{v:.1f}%', (i + (k - .5) * width, v), xytext=(0, 3), textcoords='offset points',
                        ha='center', va='bottom', fontsize=plots.TYPE['annotation_pt'], color=plots.text_safe(color))
    ax.set_yticks([])
    ax.set_ylim(0, 27)
    data = dict(groups=groups, depleted=depleted, benefits_paid=paid, unit='percent')
    assert data == record('U2')['data']
    return f, data


def home_equity(wb):
    """U3: four categorical lines, labelled at their right ends."""
    d = wb['LineChart']
    years = [int(d[f'A{i}']) for i in range(2, 27)]
    columns = [('C', 'Total home-equity debt'), ('D', 'Depository home-equity debt'),
               ('F', 'Funded HELOCs'), ('E', 'Closed-end second mortgages')]
    f, axes = plots.figure()
    ax = axes[0, 0]
    series = {}
    for index, (col, label) in enumerate(columns):
        y = [d[f'{col}{i}'] for i in range(2, 27)]
        series[label] = y
        handle = plots.line(ax, years, y, label, index=(0, 1, 3, 4)[index])
        assert equal(handle.get_ydata(), y)
    ax.set(xlim=(1998.5, 2023.5), ylim=(0, 1400), xticks=[2000, 2005, 2010, 2015, 2020, 2023],
           yticks=np.arange(0, 1401, 200), ylabel='USD billions')
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, p: f'{y:,.0f}'))
    plots.end_labels(ax)
    data = dict(years=years, series=series, unit='USD billions',
                correction='Dates use workbook column A. The source image repeats 2022 at its last tick; '
                           'column A identifies that observation as 2023.')
    assert data == record('U3')['data']
    return f, data


BUILDERS = {'U1': spending, 'U2': poverty, 'U3': home_equity}
