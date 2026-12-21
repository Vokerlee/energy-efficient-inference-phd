"""Show one research decision, history item, synthesis or short list of indexed notes."""
import argparse
from pathlib import Path
import re

import evidence

ROOT = Path(__file__).resolve().parents[1]
PROGRAM = ROOT / 'research/program'
LEVELS = ('core', 'supporting', 'others')
QUESTIONS = tuple(f'V{i}' for i in range(1, 6))


def read(path):
    return path.read_text(encoding='utf-8')


def section(text, heading):
    marker = f'## {heading}\n'
    if text.count(marker) != 1:
        raise ValueError(f'Expected one section {heading}')
    return text.split(marker)[1].split('\n## ')[0].strip()


def start():
    plan = read(PROGRAM / 'PLAN.md')
    goal, = (line for line in plan.splitlines() if line.startswith('**Goal.**'))
    current = section(plan, 'Current decision')
    return f'{goal}\n{current}\nResearch rules: research/program/RESEARCH.md · Record changes: research/program/STORAGE.md'


def resume():
    handoff = start()
    focus, = re.findall(r'\*\*Focus (V[1-5])\*\*', handoff)
    latest = next(history(focus, []))
    decision = latest.splitlines()[0].lower()
    if f'(history/{focus}.md#{decision})' not in handoff:
        raise ValueError(f'Update the current decision to {decision}')
    return f'{handoff}\n\nFrom research/program/history/{focus}.md\n{latest}'


def matches(terms, text):
    return all(word.casefold() in text.casefold() for word in terms)


def history(question, terms):
    for q in ([question] if question else QUESTIONS):
        page = PROGRAM / f'history/{q}.md'
        entries = read(page).split('\n## ')[1:]
        for entry in reversed(entries):
            if matches(terms, entry):
                yield entry.strip()


def notes(level, terms):
    titles = evidence.note_titles()
    for path, title in sorted(titles.items(), key=lambda item: (LEVELS.index(item[0].parts[1]), item[0])):
        if level and path.parts[1] != level:
            continue
        if matches(terms, f'{title} {path}'):
            yield f'{title}\n  {path}'


def evidence_hits(terms):
    for row in read(ROOT / 'research/evidence.md').splitlines():
        if row.startswith('| [') and matches(terms, row):
            report = row.split('](')[0].removeprefix('| [')
            sources = re.findall(r'\]\(\.\./(notes/[^)]+\.tex)\)', row)
            page = re.search(r'/reports/guide/topics/([a-z0-9-]+/[a-z0-9-]+\.md)\)', row)
            if page:
                report += f' → reports/guide/topics/{page[1]}'
            yield f'{report}\n  ' + '\n  '.join(sources[:3])


def check_program(files):
    """Check links to decisions and fail if the entry point grows into a log."""
    documents = {Path('research/program') / f'{name}.md' for name in
                 ('README', 'PLAN', 'IDEAS', 'METHODS', 'RESEARCH', 'STORAGE', 'SYNTHESIS')}
    documents.update(Path('research/program/history') / f'{q}.md' for q in QUESTIONS)
    if missing := documents - files:
        raise ValueError(f'Missing program files: {missing}')
    plan = read(PROGRAM / 'PLAN.md')
    current = section(plan, 'Current decision')
    if len(start()) > 1500 or len(plan) > 4000:
        raise ValueError('Keep startup under 1500 characters and the plan under 4000')
    for label in ('Focus ', 'Known.', 'Next.', 'Stop.'):
        if current.count(f'- **{label}') != 1:
            raise ValueError(f'Expected one current decision field: {label}')
    focus = re.findall(r'\*\*Focus (V[1-5])\*\*', current)
    if len(focus) != 1:
        raise ValueError('Choose one defense question V1–V5')
    for q in QUESTIONS:
        entries = list(reversed(list(history(q, []))))
        if not entries:
            raise ValueError(f'Empty history: {q}')
        for index, entry in enumerate(entries, 1):
            if entry.splitlines()[0] != f'{q}-{index:03d}':
                raise ValueError(f'Check {q} history sequence')
            if '**Limit.**' not in entry or '**Reopen when**' not in entry or '](' not in entry:
                raise ValueError(f'Incomplete {q} decision {index}')
        latest = entries[-1].splitlines()[0].lower()
        link = f'(history/{q}.md#{latest})'
        if link not in section(plan, 'Questions for the defense') or (q == focus[0] and link not in current):
            raise ValueError(f'Reconcile {q} with {latest}')
    if len(resume()) > 3000:
        raise ValueError('Keep the combined handoff and decision under 3000 characters')
    for name in ('Quality', 'Resources', 'Family'):
        if len(section(read(PROGRAM / 'SYNTHESIS.md'), name)) > 2000:
            raise ValueError(f'Shorten the {name} synthesis or link the details')
    titles = set(evidence.note_titles())
    actual = {p for p in files if p.parts[0] == 'notes' and p.suffix == '.tex'}
    if titles != actual:
        raise ValueError(f'Note search coverage changed: {titles ^ actual}')
    print(f'Checked five answer histories and a {len(start())}-character handoff')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--question', choices=QUESTIONS, type=lambda s: s.upper().replace('В', 'V'))
    mode.add_argument('--resume', action='store_true', help='Include the current decision and its limit')
    mode.add_argument('--history', action='store_true')
    mode.add_argument('--notes', action='store_true')
    mode.add_argument('--evidence', action='store_true')
    mode.add_argument('--synthesis', choices=('quality', 'resources', 'family'))
    parser.add_argument('terms', nargs='*')
    parser.add_argument('--level', choices=LEVELS)
    parser.add_argument('--limit', type=int)
    parser.add_argument('--offset', type=int, default=0)
    args = parser.parse_args()
    if args.level and not args.notes:
        parser.error('--level requires --notes')
    if args.notes:
        hits = notes(args.level, args.terms)
    elif args.evidence:
        hits = evidence_hits(args.terms)
    elif args.question or args.history:
        hits = history(args.question, args.terms)
    elif args.synthesis:
        print(section(read(PROGRAM / 'SYNTHESIS.md'), args.synthesis.capitalize()))
        return
    else:
        if args.terms:
            parser.error('Choose --notes, --history or --evidence')
        print(resume() if args.resume else start())
        return
    limit = args.limit if args.limit is not None else (1 if args.question or args.history else 4)
    if not 1 <= limit <= 10 or args.offset < 0:
        parser.error('Use 1–10 results and a nonnegative offset')
    items = list(hits)
    for result in items[args.offset:args.offset + limit]:
        print(result)
    print(f'{len(items)} match(es). Use --offset to continue.')


if __name__ == '__main__':
    main()
