"""Rebuild all 16 reference figures in the R2 style, the article proof and the gallery."""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from _workspace import REPO, prepare

PREVIEWS = REPO / 'docs/assets/examples/references'


def main():
    os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'plotting-resources-mpl'))
    os.environ.setdefault('MPLBACKEND', 'Agg')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--minimal', action='store_true', help='White backgrounds and no figure captions, sources or notes.')
    parser.add_argument('--update-previews', action='store_true',
                        help='Copy the 16 PNGs into docs/assets/examples/references/ for the README.')
    args = parser.parse_args()
    work = prepare(minimal=args.minimal)
    for name in ['render_reference_collection.py', 'render_article_context.py', 'build_gallery.py']:
        subprocess.run([sys.executable, str(work / name)], cwd=work, check=True)
    if args.update_previews:
        target = PREVIEWS / ('minimal' if args.minimal else 'styled')
        target.mkdir(parents=True, exist_ok=True)
        for png in sorted((work / 'reference-review/figures').glob('*.png')):
            shutil.copyfile(png, target / png.name)
        print('Updated previews:', target)
    print('Gallery:', work / 'gallery.html')
    print('Article proof:', work / 'article-context/all-16-figures-in-article-context.pdf')


if __name__ == '__main__':
    main()
