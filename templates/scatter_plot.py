"""Grouped scatter with a y = x reference; colour and marker shape both encode group."""
import numpy as np
from _common import ps, output_path, export

rng = np.random.default_rng(7)
GROUPS = {}
for name, noise in [('Group A', .45), ('Group B', .7), ('Group C', .9)]:
    observed = rng.uniform(4.5, 9.5, 60)
    GROUPS[name] = (observed, observed + rng.normal(0, noise, 60))
TITLE = 'Predictions track measurements in every group'
SUBTITLE = 'Predicted vs measured value for 180 held-out samples; dashed line is y = x'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Synthetic values. Points are translucent so overlaps remain visible.'


def main():
    f, axes = ps.figure(width=4.6, panel_height=3.2, grid='xy', baseline=False)
    ax = axes[0, 0]
    ax.plot([4, 10], [4, 10], color=ps.STYLE['context_dark'], lw=.9, ls=(0, (4, 3)), zorder=1)
    for i, (name, (x, y)) in enumerate(GROUPS.items()):
        ps.scatter(ax, x, y, name, index=i)
    ax.set(xlabel='Measured value', ylabel='Predicted value', xlim=(4, 10), ylim=(3, 11))
    ax.legend(loc='upper left', handletextpad=.2, borderaxespad=.6, markerscale=1.3)  # Inside an empty corner.
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES, legend=False)


if __name__ == '__main__':
    main()
