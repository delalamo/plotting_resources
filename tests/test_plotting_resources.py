import os
os.environ.setdefault('MPLBACKEND', 'Agg')
import tempfile
from pathlib import Path
import unittest
import warnings

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

warnings.simplefilter('ignore', UserWarning)  # font fallback warning on machines without Arial
import plotting_resources as plots


def _texts(ax):
    return {t.get_text(): t for t in ax.texts}


class PlottingResourcesTests(unittest.TestCase):
    def tearDown(self):
        plt.close('all')

    def test_long_captions_preserve_data_and_axes_height(self):
        f, axes = plots.figure()
        ax = axes[0, 0]
        values = np.array([2., 8., 5.])
        line = plots.line(ax, [0, 1, 2], values, 'Observed values')
        ax.set(xlabel='Input', ylabel='Response')
        f.canvas.draw()
        height = ax.bbox.height / f.dpi
        plots.finish(f, title='A long heading that must wrap without shrinking the font or changing the observations in the plot',
                     source='Source: ' + ('A detailed source credit. ' * 12),
                     notes='Notes: ' + ('A detailed explanation of uncertainty. ' * 12))
        f.canvas.draw()
        np.testing.assert_array_equal(line.get_ydata(), values)
        self.assertAlmostEqual(ax.bbox.height / f.dpi, height)
        self.assertAlmostEqual(f.get_figwidth(), 6.75)
        self.assertEqual(f._paper_layout['top_padding_pt'], f._paper_layout['bottom_padding_pt'])
        with tempfile.TemporaryDirectory() as folder:
            outputs = plots.export(f, Path(folder) / 'wrapped')
            self.assertTrue(all(p.stat().st_size > 0 for p in outputs.values()))

    def test_minimal_removes_captions_and_whitens_background_fills(self):
        f, axes = plots.figure()
        ax = axes[0, 0]
        line = plots.line(ax, [0, 1], [2, 3], 'Observed', marker=True)
        ax.set(xlabel='Input', ylabel='Response')
        plots.panel_title(ax, 'Panel title', 'a')
        annotation = ax.text(.2, .5, 'Annotation', transform=ax.transAxes, bbox=dict(facecolor=plots.STYLE['canvas']))
        self.assertNotEqual(f.get_facecolor(), (1, 1, 1, 1))
        plots.finish(f, title='REMOVE TITLE', subtitle='REMOVE SUBTITLE', source='REMOVE SOURCE',
                     notes='REMOVE NOTES', minimal=True)
        self.assertEqual(f.texts, [])
        self.assertIsNone(f._paper_layout['footer_top_pt'])
        self.assertEqual(f.get_facecolor(), (1, 1, 1, 1))
        self.assertEqual(ax.get_facecolor(), (1, 1, 1, 1))
        self.assertEqual(annotation.get_bbox_patch().get_facecolor(), (1, 1, 1, 1))
        self.assertEqual(line.get_markerfacecolor(), plots.BLUE)
        self.assertEqual(mpl.colors.to_hex(line.get_markeredgecolor()), '#ffffff')
        self.assertEqual(ax.get_xlabel(), 'Input')
        self.assertEqual(ax.get_title(loc='left'), 'Panel title')
        self.assertEqual(f.legends[0].get_texts()[0].get_text(), 'Observed')

    def test_multi_panel_defaults_to_text_width(self):
        f, axes = plots.figure(2, 2, sharex=True, sharey=True)
        plots.finish(f, title='Shared panels')
        self.assertAlmostEqual(f.get_figwidth() * 72, 486)
        self.assertEqual(len(axes.flat), 4)

    def test_axes_have_no_box_frame_and_a_white_plot_area(self):
        f, axes = plots.figure()
        ax = axes[0, 0]
        self.assertEqual(mpl.colors.to_hex(ax.get_facecolor()), '#ffffff')
        self.assertEqual([s for s, spine in ax.spines.items() if spine.get_visible()], ['bottom'])
        self.assertEqual(mpl.colors.to_hex(f.get_facecolor()), plots.STYLE['canvas'].lower())

    def test_y_axis_title_moves_above_the_axis_unless_a_panel_title_is_present(self):
        f, axes = plots.figure(1, 2)
        left, right = axes[0]
        left.set_ylabel('Score')
        right.set_ylabel('Count')
        plots.panel_title(right, 'Panel', 'b')
        plots.finish(f)
        self.assertEqual(left.get_ylabel(), '')
        label = _texts(left)['Score']
        f.canvas.draw()
        self.assertGreater(label.get_window_extent().y0, left.get_window_extent().y1)
        self.assertEqual(label.get_rotation(), 0)
        self.assertEqual(right.get_ylabel(), 'Count')

    def test_end_labels_do_not_overlap_and_replace_the_legend(self):
        f, axes = plots.figure()
        ax = axes[0, 0]
        for i, final in enumerate([50, 50.5, 51]):
            plots.line(ax, [0, 1], [0, final], f'Series {i}', index=i)
        plots.end_labels(ax)
        plots.finish(f)
        f.canvas.draw()
        boxes = [t.get_window_extent() for t in ax.texts]
        self.assertEqual(len(boxes), 3)
        ys = sorted(b.y0 for b in boxes)
        heights = [b.height for b in boxes]
        self.assertTrue(all(b - a >= min(heights) * .95 for a, b in zip(ys, ys[1:])))
        self.assertEqual(f.legends, [])

    def test_end_labels_sit_beside_the_plot_and_wrap(self):
        f, axes = plots.figure()
        ax = axes[0, 0]
        long_name = 'A deliberately long series name that must wrap'
        plots.line(ax, [0, 1], [0, 1], long_name, index=0)
        plots.line(ax, [0, 1], [0, .95], 'Short', index=1)
        ax.set_xlim(-.2, 1.3)  # padded limits: the last point is inside the plot
        plots.end_labels(ax)
        bars = plots.figure()[1][0, 0]
        plots.stacked_bars(bars, ['A', 'B'], {'First': [.4, .6], 'Second': [.6, .4]})
        for fig, axis in [(f, ax), (bars.figure, bars)]:
            plots.finish(fig)
            fig.canvas.draw()
            plot = axis.get_window_extent()
            gap = plots.LAYOUT['end_label_offset_pt'] * fig.dpi / 72
            for t in axis.texts:
                box = t.get_window_extent()
                self.assertAlmostEqual(box.x0, plot.x1 + gap, delta=.5)
                self.assertLessEqual(box.width * 72 / fig.dpi, plots.LAYOUT['end_label_max_width_pt'] + .5)
                self.assertLessEqual(box.x1, fig.bbox.x1)
        self.assertIn('\n', _texts(ax)[next(k for k in _texts(ax) if k.startswith('A deliberately'))].get_text())
        boxes = sorted((t.get_window_extent() for t in ax.texts), key=lambda b: b.y0)
        self.assertLessEqual(boxes[0].y1, boxes[1].y0)

    def test_legend_sits_above_the_chart_by_default(self):
        f, axes = plots.figure()
        ax = axes[0, 0]
        plots.grouped_bars(ax, ['A', 'B'], {'One': [1, 2], 'Two': [2, 1]})
        plots.finish(f, title='Title')
        f.canvas.draw()
        self.assertGreater(f.legends[0].get_window_extent().y0, ax.get_window_extent().y1)
        self.assertEqual(f._paper_layout['legend_position'], 'top')

    def test_focus_is_last_and_references_are_opaque(self):
        f, axes = plots.figure()
        ax = axes[0, 0]
        focus = [2, 3, 4]
        references = {'A': [1, 2, 3], 'B': [4, 5, 6]}
        plots.emphasis_lines(ax, [0, 1, 2], focus, references)
        self.assertEqual(ax.lines[-1].get_color(), plots.BLUE)
        np.testing.assert_array_equal(ax.lines[-1].get_ydata(), focus)
        for line, values in zip(ax.lines[:-1], references.values()):
            self.assertEqual(line.get_alpha(), 1)
            self.assertEqual(line.get_linestyle(), '-')
            np.testing.assert_array_equal(line.get_ydata(), values)
        plots.finish(f)
        self.assertEqual(_texts(ax)['Selected method'].get_fontweight(), 'bold')

    def test_stacks_do_not_renormalize_source_rounding(self):
        f, axes = plots.figure()
        totals = plots.stacked_bars(axes[0, 0], ['A', 'B'], {'First': [.4, .6], 'Second': [.599, .401]})
        np.testing.assert_allclose(totals, [.999, 1.001])

    def test_new_chart_helpers_render(self):
        rng = np.random.default_rng(0)
        f, axes = plots.figure(2, 2, panel_height=1.6)
        plots.scatter(axes[0, 0], rng.normal(size=20), rng.normal(size=20), 'Points')
        plots.distribution(axes[0, 1], [rng.normal(size=10), rng.normal(1, 1, 10)], ['A', 'B'], reference=0)
        mesh, bar = plots.heatmap(axes[1, 0], [[1, -.5], [-.5, 1]], ['x', 'y'], ['x', 'y'], triangle='lower')
        self.assertEqual(mesh.get_cmap().name, plots.DIVERGING.name)
        plots.dot_plot(axes[1, 1], ['a', 'b', 'c'], {'One': [1, 2, 3], 'Two': [2, 3, 1]})
        with tempfile.TemporaryDirectory() as folder:
            plots.export(f, Path(folder) / 'helpers', formats=('png',))

    def test_palette_labels_meet_text_contrast(self):
        self.assertEqual(len(plots.COLORS), 6)
        for color in [*plots.COLORS, '#E0C030']:
            self.assertGreaterEqual(plots.contrast(plots.text_safe(color)), 4.5)
        with self.assertRaises(ValueError):
            f, axes = plots.figure()
            plots.line(axes[0, 0], [0, 1], [0, 1], 'Seventh', index=6)

    def test_style_context_restores_rcparams(self):
        mpl.rcdefaults()
        before = mpl.rcParams['axes.facecolor']
        with plots.style():
            self.assertEqual(mpl.rcParams['figure.facecolor'], plots.STYLE['canvas'])
        self.assertEqual(mpl.rcParams['axes.facecolor'], before)

    def test_figures_never_exceed_the_text_width(self):
        self.assertAlmostEqual(plots.max_chart_width(), 6.25)
        with self.assertRaises(ValueError):
            plots.figure(width=6.5)
        f, axes = plots.figure(1, 2)
        f.set_size_inches(9, f.get_figheight())  # widened behind the library's back
        with self.assertRaises(ValueError):
            plots.finish(f)

    def test_lollipop_small_multiples_share_method_labels(self):
        f, axes = plots.figure(1, 3, sharey=True)
        names = ['Baseline', 'Other', 'Ours']
        for j, ax in enumerate(axes[0]):
            plots.lollipop(ax, names, [.5 + j / 10, .6, .9], highlight=2)
        f.canvas.draw()
        left = [t for t in axes[0, 0].get_yticklabels() if t.get_text()]
        self.assertEqual([t.get_text() for t in left], names)
        self.assertEqual(left[2].get_fontweight(), 'bold')
        self.assertFalse(any(t.get_visible() and t.get_text() for t in axes[0, 1].get_yticklabels()))


if __name__ == '__main__':
    unittest.main()
