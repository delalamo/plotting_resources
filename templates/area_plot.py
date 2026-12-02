"""Cumulative series with light fills, direct labels and an annotated event."""
from _common import ps, output_path, export

X = [2020, 2021, 2022, 2023, 2024, 2025]
DATA = {'Evaluation / application': [2, 6, 14, 29, 48, 65],
        'Methodological contribution': [1, 2, 5, 8, 12, 17]}
EVENT = (2022.5, 'Benchmark released')  # Use None to omit the annotation.
TITLE = 'Applications now outnumber methods four to one'
SUBTITLE = 'Cumulative publications by type'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Synthetic cumulative totals. The areas overlap; they are not stacked.'


def main():
    f, axes = ps.figure()
    ax = axes[0, 0]
    for (name, y), color in zip(DATA.items(), [ps.BRICK, ps.BLUE]):
        ps.area(ax, X, y, name, color=color)
    if EVENT:
        ps.reference_line(ax, EVENT[0], orientation='v', label=EVENT[1])
    ax.set(ylabel='Cumulative publications', ylim=(0, 75), xticks=X)
    ps.end_labels(ax)
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES)


if __name__ == '__main__':
    main()
