"""Several series across categories on one shared axis: a readable radar alternative."""
from _common import ps, output_path, export

CATEGORIES = ['Accuracy', 'Recall', 'Precision', 'Robustness', 'Coverage']
DATA = {'Method A': [83, 75, 88, 72, 80], 'Method B': [76, 81, 73, 68, 79], 'Method C': [70, 68, 77, 83, 71]}
TITLE = 'Each method has a different strength'
SUBTITLE = 'Five evaluation dimensions on a common 0–100 scale; bars span the range'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Synthetic comparable scores. The same data as radar_plot.py.'


def main():
    f, axes = ps.figure(panel_height=2.2)
    ax = axes[0, 0]
    ps.dot_plot(ax, CATEGORIES, DATA)
    ax.set(xlim=(60, 95), xlabel='Score')
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES)


if __name__ == '__main__':
    main()
