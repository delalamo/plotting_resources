"""Stack supplied values; the helper never silently renormalises them.

Set ORDERED = True when the components have a natural order (for example none
to complete); they then use a light-to-dark scale. Otherwise categorical
colours are used.
"""
from _common import ps, output_path, export

CATEGORIES = ['Condition A', 'Condition B', 'Condition C', 'Condition D']
DATA = {'None': [.28, .20, .14, .09],
        'Partial': [.32, .30, .26, .21],
        'Major': [.25, .30, .32, .34],
        'Complete': [.15, .20, .28, .36]}
ORDERED = True
TITLE = 'Complete responses rise across conditions'
SUBTITLE = 'Share of cases by outcome; each column sums to one'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Values are used as supplied. These illustrative columns sum to one.'


def main():
    f, axes = ps.figure()
    ax = axes[0, 0]
    ps.stacked_bars(ax, CATEGORIES, DATA, ordered=ORDERED, values=True, percent=True)
    ax.set(ylabel='Share of cases', ylim=(0, 1), yticks=[0, .25, .5, .75, 1])
    ax.grid(False)
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES)


if __name__ == '__main__':
    main()
