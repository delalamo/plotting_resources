"""Annotated matrix. Mixed-sign data use the diverging scale centred at zero."""
import numpy as np
from _common import ps, output_path, export

LABELS = ['Age', 'BMI', 'SBP', 'DBP', 'LDL', 'HDL', 'HbA1c', 'eGFR']
rng = np.random.default_rng(3)
latent = rng.normal(size=(400, 3))
loadings = np.array([[.6, .1, .2], [.5, .6, 0], [.7, .4, 0], [.5, .5, 0], [.2, .6, .1], [-.1, -.6, .1],
                     [.3, .7, 0], [-.7, -.1, .3]])
MATRIX = np.corrcoef((latent @ loadings.T + rng.normal(0, .6, (400, 8))).T)
TITLE = 'Metabolic markers cluster together'
SUBTITLE = 'Pearson correlation between features, n = 400'
SOURCE = 'Source: Illustrative data; replace with your source.'
NOTES = 'Notes: Synthetic values. Only the lower triangle is shown because the matrix is symmetric.'


def main():
    f, axes = ps.figure(width=4.6, panel_height=3.2, grid='', baseline=False)
    ps.heatmap(axes[0, 0], MATRIX, LABELS, LABELS, triangle='lower', vmax=1)
    export(f, output_path(__file__), title=TITLE, subtitle=SUBTITLE, source=SOURCE, notes=NOTES, legend=False)


if __name__ == '__main__':
    main()
