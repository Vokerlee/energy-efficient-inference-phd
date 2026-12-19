"""Build a reverse index from explicit note citations and the application guide."""

import argparse
from collections import defaultdict
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EXPERIMENTS = "https://github.com/Vokerlee/tensor-inference-experiments/"
REFERENCE = re.compile(
    re.escape(EXPERIMENTS) + r"(blob|tree)/([^/]+)/([^}\s)#]+)"
)
CATALOGUE = "27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e"
ARCHIVE = "abd13bb60fe1faee67c86fadc3cce93d54a09823"
LEGACY = {
    "convolution-lowering-feed-retirement-and-receiver-20261216",
    "paired-code-observations",
    "address-observations-and-commitment",
    "irrevocable-retention-with-shared-normalization-20261217",
}


def note_titles():
    names = {}
    for page in (ROOT / "notes").rglob("README.md"):
        text = page.read_text(encoding="utf-8")
        for title, pdf in re.findall(r"\[([^\]]+)\]\(([^)]+\.pdf)\)", text):
            path = (page.parent / pdf).resolve().relative_to(ROOT)
            names[path.with_suffix(".tex")] = title
    return names


def references(source):
    text = (ROOT / source).read_text(encoding="utf-8")
    for kind, revision, path in REFERENCE.findall(text):
        if revision == "master" and source.stem in LEGACY:
            revision = ARCHIVE
        if not re.fullmatch(r"[a-f0-9]{40}", revision):
            raise SystemExit(f"Pin the experiment commit in {source}: {revision}")
        yield kind, revision, path.rstrip("/")


def target_label(path):
    if path.endswith("/README.md"):
        return path.removesuffix("/README.md").split("/")[-1] + "/README.md"
    return path.split("/")[-1]


def day_page(path):
    match = re.match(r"reports/(?:statistics/)?(\d{4}-\d{2}-\d{2})", path)
    if match:
        return "blob", CATALOGUE, f"reports/catalogue/{match.group(1)}.md"


def verify(repo, targets):
    objects = [f"{revision}:{path}" for _, revision, path in sorted(targets)]
    result = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "--batch-check=%(objecttype)"],
        input="\n".join(objects) + "\n", text=True, capture_output=True, check=True,
    )
    for target, actual in zip(sorted(targets), result.stdout.splitlines(), strict=True):
        if actual != target[0]:
            raise SystemExit(f"Missing or wrong object in experiment history: {target}")


def render(repo):
    citations = defaultdict(set)
    titles = note_titles()
    for source in titles:
        for record in references(source):
            citations[record].add(source)

    guide = Path("research/applications.md")
    comparisons = defaultdict(set)
    section = None
    for line in (ROOT / guide).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:]
        if section:
            for _, _, path in REFERENCE.findall(line):
                comparisons[path.removesuffix("/README.md")].add(section)

    if repo:
        days = {day_page(path) for _, _, path in citations}
        verify(repo, set(citations) | set(references(guide)) | (days - {None}))

    lines = [
        "# From experiment records to notes", "",
        "[Research map](README.md) · [Experiment sequences](applications.md) · "
        "[Notes by question](../notes/README.md)", "",
        "Search for a report identifier or a note title. The middle column lists "
        "direct repository links found in the LaTeX source. A citation can provide "
        "inputs, a comparison or a counterexample. Read the source for its role. "
        "The last column links the application guide by matching path, possibly "
        "at another revision. Its comparisons can include reports outside the notes.", "",
        "Open **Day links** and find the identifier in the first column to see "
        "which reports link to that record and which records it links to. "
        f"This navigation uses the catalogue at `{CATALOGUE[:8]}`. "
        "The record links use the cited revision. For older branch links the index "
        f"uses the inspected archive at `{ARCHIVE[:8]}`. This preserves a lookup "
        "snapshot without assigning a historical revision to the original author. "
        "Hosted runs and indirect references are outside this index.", "",
    ]
    previous = None
    for record in sorted(citations, key=lambda x: (x[2].split('/')[0], target_label(x[2]), x[1])):
        _, _, path = record
        group = path.split("/")[0]
        if group != previous:
            if previous:
                lines.append("")
            label = {"models": "Model cards", "docs": "Protocols", "reports": "Reports and data",
                     "scripts": "Experiment code"}
            lines.extend([f"## {label.get(group, group)}", "",
                          "| Record | Notes that cite it | Related comparison |", "|---|---|---|"])
            previous = group
        url = EXPERIMENTS + "/".join(record)
        record_link = f"[{target_label(path)}]({url})"
        day = day_page(path)
        if day:
            record_link += f" · [Day links]({EXPERIMENTS}{'/'.join(day)})"
        notes = [
            f"[{titles[s]}](../{s.with_suffix('.pdf')}) · [TeX](../{s})"
            for s in sorted(citations[record])
        ]
        related = [
            f"[{name}](applications.md#{name.lower().replace(' ', '-')})"
            for name in sorted(comparisons[path.removesuffix("/README.md")])
        ]
        lines.append(f"| {record_link} | {'<br>'.join(notes)} | {'<br>'.join(related)} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--verify-with", type=Path, help="Local experiment Git checkout with history")
    args = parser.parse_args()
    page = HERE / "evidence.md"
    text = render(args.verify_with)
    if args.check:
        if not page.exists() or page.read_text(encoding="utf-8") != text:
            raise SystemExit("Run python3 research/evidence.py and include evidence.md")
    else:
        page.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
