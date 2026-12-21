# Maintaining the research record

Use the [research protocol](research/program/RESEARCH.md) for deciding
what would change a claim and the [storage protocol](research/program/STORAGE.md)
for recording its consequences. Start from the [current question](research/program/PLAN.md).

Keep the [cumulative assessment](research/program/ASSESSMENT.md) distinct
from local history. Apply the [series gate](research/program/RESEARCH.md#series-gate)
and update the affected [group conclusion](research/program/SERIES.md)
before publishing a coherent research result. Preserve old long collections
as references and follow the storage protocol for new focused derivations.

Every change should leave a route from a question to its assumptions,
evidence and limits. Follow the relevant row when adding, revising,
moving or superseding material. A correction belongs with the affected
claim and links in the same change.

| Change | Where it belongs | What to keep connected |
|---|---|---|
| A central conclusion or open question changes | [Research map](research/README.md) and [overview](README.md) | State the change and its scope. Update the [derivation summary](research/results.md), [limits](research/limitations.md) or [applications](research/applications.md) where relevant. |
| A proof or reusable argument | [Notes](notes/README.md) | Use **core** for the main chain of claims, **supporting** for reusable arguments that alter a bound or design choice, **others** for a specialized case under one topic. Link both TeX and compiled PDF in the corresponding index. Update topic counts and link every core result from the derivation summary. |
| A source | [Literature](literature/README.md) | Keep one canonical card per source. Record version, primary link, reading scope, result and limits. Explain its role in a topic review. Use [related methods](literature/related.md) for a cross-cutting foundation. Reuse the card wherever relevant. |
| A measurement, simulation or replay | [Experiments repository](https://github.com/Vokerlee/tensor-inference-experiments/blob/59a405c542a0fe1e84baae9c5f744ad33a86d74b/reports/README.md#adding-a-report) | Publish the inputs, controls, scripts and report there. Link its immutable revision here where it informs a claim. Update the [application guide](research/applications.md) when a comparison changes the interpretation. |
| A manuscript | [Publications](publications/README.md) | Follow the publication's own build and source conventions. Keep supporting derivations and reproducible experiments discoverable independently. |

## Explain the connection

- State which earlier result is used, which assumptions are inherited and
  what changes. Label a proof, example, empirical test, modeled estimate,
  conjecture or counterexample according to the actual evidence.
- In a note define the quantities, give the derivation and name the sources
  for borrowed steps. Identify an experimental record by a full Git commit
  URL in the LaTeX source. Describe exactly what the record supports.
- Compare a new experiment with its predecessor under explicit controls.
  Identify shared inputs, imposed operations, quality criteria and resource
  budgets. Keep conflicting results and state what would change the verdict.
- Preserve old paths when possible. For a move, update all inbound links and
  provide a pointer at a published entry point. Keep dated evidence and
  previous conclusions recoverable. A new interpretation must explain the
  change. An automatic link shows a citation only.

## Before opening a pull request

Use Python 3.10 or later with the standard library from the repository root.
Stage new files before checking. Regenerate the affected pages and include
them in the same change.

```sh
python3 literature/catalogue.py
python3 research/evidence.py
python3 research/check.py
```

With a local experiments checkout containing the relevant Git history,
also verify the pinned objects used by the notes and applications.

```sh
python3 research/evidence.py --check --verify-with code/tensor-inference-experiments
```

For a new report citation, use an experiment checkout containing the
published guide. Advance `CATALOGUE` in `research/evidence.py` if needed
to cover both the day page and the thematic collection. Run
`python3 research/evidence.py --verify-with code/tensor-inference-experiments`
and include both generated files, `research/report-routes.tsv` and
`research/evidence.md`. The table stores only the membership needed for
offline navigation checks. Verification with Git reads the collections
again and checks the cited objects. Keep original citations pinned to
their evidence revisions.

The navigation check covers note placement and pairs, indexes, selected
local links and catalogue freshness. Review the reasoning and the scope
of each link manually. Build changed notes and check the rendered PDFs.
The archived [earlier annotations](literature/annotations.md) preserve
the previous literature index. Make new entries in the current structure.
