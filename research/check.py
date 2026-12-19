"""Check the research reading paths using the Git index and local documents."""

from collections import Counter
from pathlib import Path
import re
import subprocess
import sys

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
        "research/evidence.md",
    )}
    guides.update(p for p in files if p.match("notes/others/*/README.md"))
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


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True)
    files = {Path(name) for name in tracked.split("\0") if name}
    check_notes(files)
    check_guides(files)
    for script in ("literature/catalogue.py", "research/evidence.py"):
        subprocess.run([sys.executable, script, "--check"], cwd=ROOT, check=True)
    print("Both generated indexes are current")


if __name__ == "__main__":
    main()
