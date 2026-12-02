"""Categorical lines with uncertainty bands and direct end labels.

Copy this file, replace the data and captions, then run it.
"""
import numpy as np
from _common import ps, output_path, export

X = np.arange(0, 11)
DATA = {'Method A': [22, 42, 51, 56, 59, 61, 62.5, 63.4, 64, 64.4, 64.6],
        'Method B': [22, 29, 34, 37, 39, 40, 41, 41.6, 42, 42.3, 42.5],
        'Method C': [22, 24, 27, 29, 30, 31, 31.5, 32, 32.2, 32.4, 32.5]}
SPREAD = {name: 1 + 2.5 * np.exp(-.3 * X) for name in DATA}  # Use None to omit bands.
TITLE = 'Method A improves fastest and plateaus highest'
SUBTITLE = 'Score across training steps, mean of five runs; bands show ±1 SD'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Synthetic values demonstrate the template, not experimental results.'


def main():
    f, axes = ps.figure()
    ax = axes[0, 0]
    for i, (name, y) in enumerate(DATA.items()):
        y = np.asarray(y)
        if SPREAD:
            ps.band(ax, X, y - SPREAD[name], y + SPREAD[name], index=i)
        ps.line(ax, X, y, name, index=i)
    ax.set(xlabel='Training step', ylabel='Score', ylim=(0, 70), xticks=X)
    ps.end_labels(ax)  # Label each line at its end instead of using a legend.
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES)


if __name__ == '__main__':
    main()
