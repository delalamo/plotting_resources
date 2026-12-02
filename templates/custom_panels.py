"""Scaffold for custom Matplotlib content; keep the shared final layout and export."""
import numpy as np
from _common import ps, output_path, export

TITLE = 'A custom scientific illustration'
SUBTITLE = 'Ordinary Matplotlib drawing commands inherit the selected style'
SOURCE = 'Source: Illustrative equations and seeded synthetic points.'
NOTES = 'Notes: Math uses the Arial/STIX setup. Replace the drawing sections with your own content.'


def main():
    f, axes = ps.figure(1, 2, panel_height=2.2, grid='xy')
    left, right = axes[0]
    # EDIT THIS PANEL: functions, custom annotations, or your own data.
    x = np.linspace(-3, 3, 150)
    for i, mu in enumerate([-.8, .8]):
        ps.line(left, x, np.exp(-.5 * (x - mu) ** 2) / np.sqrt(2 * np.pi), f'Distribution {i + 1}', index=i)
    left.set(xlabel='Value', ylabel='Density', ylim=(0, .52))
    left.text(.03, .92, r'$p(x\mid\mu)=\mathcal{N}(\mu,1)$', transform=left.transAxes, va='top')
    # EDIT THIS PANEL: ordinary Matplotlib scatter, shapes, arrows, etc.
    rng = np.random.default_rng(42)
    x = rng.normal(size=80)
    y = .65 * x + rng.normal(scale=.45, size=80)
    ps.scatter(right, x, y, '_observations')
    right.set(xlabel='Feature 1', ylabel='Feature 2')
    for i, (ax, title) in enumerate(zip(axes.flat, ['Conditional distribution', 'Illustrative observations'])):
        ps.panel_title(ax, title, chr(97 + i))
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES)


if __name__ == '__main__':
    main()
