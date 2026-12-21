"""Check the research reading paths using the Git index and local documents."""

from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import argparse

import navigate

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)\)")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check_notes(files):
    notes = {p for p in files if p.parts[0] == "notes" and p.suffix in {".pdf", ".tex"}}
    sources = {p.with_suffix(".tex") for p in notes}
    counts = Counter()
    for source in sorted(sources):
        folder = source.parent
        if folder == Path("notes/core"):
            index = Path("notes/README.md")
            require(f"](../{source})" in read("research/results.md"), f"Unmapped core claim {source}")
        elif folder == Path("notes/supporting"):
            index = folder / "README.md"
        elif folder.parent == Path("notes/others"):
            index = folder / "README.md"
            counts[folder.name] += 1
        else:
            raise SystemExit(f"Choose a note level and topic for {source}")
        require(index in files, f"Missing note index {index}")
        page = read(index)
        for link in re.findall(r"\\href\{([^}:]+\.pdf)\}", read(source)):
            target = (ROOT / folder / link).resolve().relative_to(ROOT)
            require(target in notes, f"Broken PDF reference in {source}: {link}")
        for part in (source, source.with_suffix(".pdf")):
            require(part in notes, f"Missing tracked note file {part}")
            require(f"]({part.relative_to(index.parent)})" in page, f"Link {part} from {index}")

    rows = re.findall(r"\]\(([\w-]+)/README.md\) \| [^|\n]+ \| (\d+) \|", read("notes/others/README.md"))
    listed = {folder: int(number) for folder, number in rows}
    require(listed == dict(counts), f"Update notes/others/README.md counts to {dict(counts)}")
    print(f"Checked {len(sources)} indexed note pairs")


def check_guides(files):
    guides = {Path(p) for p in (
        "README.md", "CONTRIBUTING.md", "code/README.md", "literature/README.md",
        "literature/related.md", "notes/README.md", "notes/supporting/README.md",
        "notes/others/README.md", "research/README.md", "research/foundations.md",
        "research/results.md", "research/limitations.md", "research/applications.md",
        "research/evidence.md", ".agents/skills/phd-resume/SKILL.md",
        ".agents/skills/phd-assess/SKILL.md",
    )}
    guides.update(p for p in files if p.match("notes/others/*/README.md"))
    guides.update(p for p in files if p.is_relative_to('research/program') and p.suffix == '.md')
    directories = {parent for p in files for parent in p.parents}
    for page in sorted(guides):
        require(page in files, f"Missing tracked guide {page}")
        for link in LINK.findall(read(page)):
            if ":" in link:
                continue
            path, _, anchor = link.partition("#")
            target = (ROOT / page.parent / path).resolve().relative_to(ROOT) if path else page
            require(target in files or target in directories, f"Broken link in {page}: {link}")
            if anchor and target.suffix == ".md":
                headings = re.findall(r"^#+ (.+)$", read(target), re.MULTILINE)
                slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                require(anchor in slugs, f"Broken section in {page}: {link}")
    print(f"Checked {len(guides)} navigation pages")


def check_preservation(base, files):
    require(re.fullmatch('[a-f0-9]{40}', base), 'Use the full base revision')
    previous = subprocess.check_output(
        ['git', 'ls-tree', '-r', '--name-only', '-z', base], cwd=ROOT, text=True
    ).split('\0')
    substantive_change = False
    for name in previous:
        if not name.endswith('.md'):
            continue
        path = Path(name)
        require(path in files, f'Retain the existing Markdown path {name}')
        if path.is_relative_to('research/program/history'):
            old = subprocess.check_output(['git', 'show', f'{base}:{name}'], cwd=ROOT)
            require((ROOT / path).read_bytes().startswith(old), f'Append a correction to {name}')
            substantive_change |= (ROOT / path).read_bytes() != old
        elif path.parent == Path('research/program') or path.is_relative_to('research/program/derivations'):
            old = subprocess.check_output(['git', 'show', f'{base}:{name}'], cwd=ROOT, text=True)
            new = read(path)
            check_collection_growth(path, old, new)
            if path.stem in ('COMPOSITION', 'FORMAT', 'SERVICE', 'ARCHITECTURE', 'ADMISSION', 'METHODS') or path.is_relative_to('research/program/derivations'):
                substantive_change |= old != new
    substantive_change |= any(
        path.is_relative_to('research/program/derivations') and str(path) not in previous
        for path in files
    )
    if substantive_change and 'research/program/SERIES.md' in previous:
        old_groups = subprocess.check_output(
            ['git', 'show', f'{base}:research/program/SERIES.md'], cwd=ROOT, text=True
        )
        require(read(Path('research/program/SERIES.md')) != old_groups,
                'Update the affected group conclusion for changed research evidence')


def check_collection_growth(path, old, new):
    if len(old.splitlines()) > 800:
        old_headings = set(re.findall(r'^#{2,6} .+$', old, re.M))
        added = set(re.findall(r'^#{2,6} .+$', new, re.M)) - old_headings
        require(not added, f'Put new derivations in a focused page, not the long collection {path}')
        require(len(new) <= len(old) + 2000,
                f'Limit in-place corrections in {path}; publish a linked focused argument')


def check_derivations(files):
    for path in files:
        if not path.is_relative_to('research/program/derivations') or path.suffix != '.md':
            continue
        text = read(path)
        require(len(text) <= 12000, f'Keep one focused argument under 12000 characters: {path}')
        for field in ('Series', 'Status', 'Basis', 'Limit'):
            require(text.count(f'**{field}.**') == 1, f'Missing or repeated {field}: {path}')
        group = re.search(r'^\*\*Series\.\*\* \[[^]]+\]\(\.\./SERIES.md#([a-z]+)\)', text, re.M)
        require(group and group[1] in navigate.SERIES, f'Link the owning series: {path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', help='Check preservation against a PR base revision')
    args = parser.parse_args()
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True)
    files = {Path(name) for name in tracked.split("\0") if name}
    if args.base:
        check_preservation(args.base, files)
    check_notes(files)
    check_guides(files)
    check_derivations(files)
    navigate.check_program(files)
    for script in ("literature/catalogue.py", "research/evidence.py"):
        subprocess.run([sys.executable, script, "--check"], cwd=ROOT, check=True)
    print("Both generated indexes are current")


if __name__ == "__main__":
    main()
