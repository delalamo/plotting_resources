"""Radar on a common scale. Consider dot_plot.py first: it is easier to read.

Heterogeneous benchmark scales need explicit, documented normalisation.
"""
from _common import ps, output_path, export

CATEGORIES = ['Accuracy', 'Recall', 'Precision', 'Robustness', 'Coverage']
DATA = {'Method A': [83, 75, 88, 72, 80], 'Method B': [76, 81, 73, 68, 79], 'Method C': [70, 68, 77, 83, 71]}
TITLE = 'Each method has a different strength'
SUBTITLE = 'Five evaluation dimensions on a common 0–100 scale'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Synthetic comparable scores; no per-axis normalisation is applied.'


def main():
    f, axes = ps.figure(projection='polar', panel_height=2.6)
    ps.radar(axes[0, 0], CATEGORIES, DATA)
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES)


if __name__ == '__main__':
    main()
