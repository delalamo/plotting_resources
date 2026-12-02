"""Every observation as a point, with a box for median and IQR."""
import numpy as np
from _common import ps, output_path, export

rng = np.random.default_rng(11)
GROUPS = {'Control': rng.normal(1.0, .18, 36), 'Treatment A': rng.normal(1.32, .25, 36),
          'Treatment B': rng.normal(.82, .2, 36), 'Combination': rng.normal(1.55, .38, 36)}
REFERENCE = 1.0  # Use None to omit the dashed reference line.
TITLE = 'The combination raises expression most, and most variably'
SUBTITLE = 'Relative expression per replicate (n = 36 each); box shows median and interquartile range'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Synthetic values. Whiskers extend to 1.5 × IQR; every observation is shown.'


def main():
    f, axes = ps.figure()
    ax = axes[0, 0]
    colors = [ps.STYLE['context_dark'], ps.BLUE, ps.BRICK, ps.GOLD]
    ps.distribution(ax, list(GROUPS.values()), list(GROUPS), colors=colors, reference=REFERENCE)
    ax.set(ylabel='Relative expression')
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES, legend=False)


if __name__ == '__main__':
    main()
