"""Build an isolated workspace for the reference-gallery renderers.

The renderers expect their inputs, sibling scripts and outputs under one root.
Copying them into build/ keeps generated files out of the tracked source
directories. No saved export is required.

The settings are the package's live R2 settings
(src/plotting_resources/selected_style.json), copied as selected-style.json with
rendering.minimal set for the requested mode. The renderers refuse to run if
that copy differs from the installed package's settings.
"""
from pathlib import Path
import json
import shutil

REPO = Path(__file__).resolve().parents[2]
LIVE_SETTINGS = REPO / 'src/plotting_resources/selected_style.json'


def copy_tree(source, target):
    if source.exists():
        shutil.copytree(source, target, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))


def workspace(minimal=False):
    return REPO / ('build/reference-gallery/minimal/figures4papers-minimal' if minimal
                   else 'build/reference-gallery/figures4papers-minimal')


def prepare(minimal=False):
    work = workspace(minimal)
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    copy_tree(REPO / 'examples/data/inputs', work)
    copy_tree(REPO / 'third_party/figures4papers', work / 'upstream')
    for path in (REPO / 'examples/reference_gallery/scripts').glob('*.py'):
        shutil.copyfile(path, work / path.name)
    for name in ['pyproject.toml', 'LICENSE']:
        shutil.copyfile(REPO / name, work / name)
    shutil.copyfile(REPO / 'docs/style-guide.md', work / 'README.md')
    settings = json.loads(LIVE_SETTINGS.read_text())
    settings['rendering']['minimal'] = minimal
    (work / 'selected-style.json').write_text(json.dumps(settings, indent=2) + '\n')
    return work
