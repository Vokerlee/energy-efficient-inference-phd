"""Build the paper index from canonical cards and links in review pages."""

import argparse
from collections import defaultdict
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "catalogue"
CARD = re.compile(r"\]\((?:\.\./)?papers/([\w.-]+\.md)")


def collect():
    sources = defaultdict(list)
    topics = sorted((ROOT / "topics").glob("*.md"))
    guide = (ROOT / "README.md").read_text(encoding="utf-8")
    for page in [*topics, ROOT / "related.md"]:
        target = page.relative_to(ROOT)
        if f"]({target})" not in guide:
            raise SystemExit(f"Link {target} from the reading guide")
        label = "Related" if page.parent == ROOT else page.name.split("-")[0]
        for name in set(CARD.findall(page.read_text(encoding="utf-8"))):
            sources[name].append(f"[{label}](../{target})")

    cards = {p.name: p for p in (ROOT / "papers").glob("*.md")}
    missing = set(sources) - cards.keys()
    orphaned = cards.keys() - set(sources)
    if missing or orphaned:
        raise SystemExit(f"Missing cards {sorted(missing)}. Missing review links {sorted(orphaned)}")

    groups = defaultdict(list)
    for name, card in sorted(cards.items()):
        heading = card.read_text(encoding="utf-8").splitlines()[0]
        if not heading.startswith("# "):
            raise SystemExit(f"Missing title in {name}")
        title = heading[2:].strip().replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;")
        year = name[:4] if name[:4].isdigit() else "other"
        group = "before-2020" if year < "2020" else year
        groups[group].append(
            f"| {year} | [{title}](../papers/{name}) | {' · '.join(sources[name])} |"
        )
    return groups


def pages():
    index = [
        "# Paper catalogue", "", "[Reading guide](../README.md) · "
        "[Topic numbers](../README.md#topic-reviews) · [Earlier annotations](../annotations.md)", "",
        "The year follows the record identifier. Check the card for publication "
        "and revision dates. Each entry links back to the reviews that cite it. "
        "A card can appear in several reviews and is counted once.", "",
        "| Record year | Cards |", "|---|---:|",
    ]
    for group, rows in sorted(collect().items(), reverse=True):
        title = group.replace("-", " ").capitalize()
        index.append(f"| [{title}]({group}.md) | {len(rows)} |")
        page = [
            "# " + title, "", "[All years](README.md) · [Topic numbers](../README.md#topic-reviews)",
            "", "| Year | Paper | Review links |", "|---|---|---|", *rows,
        ]
        yield group + ".md", "\n".join(page) + "\n"
    yield "README.md", "\n".join(index) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs = dict(pages())
    obsolete = {p.name for p in OUT.glob("*.md")} - outputs.keys()
    if obsolete:
        raise SystemExit(f"Review obsolete pages before removal: {sorted(obsolete)}")
    if not args.check:
        OUT.mkdir(exist_ok=True)
    for name, content in outputs.items():
        path = OUT / name
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Run python3 literature/catalogue.py to refresh {name}")
        else:
            path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
