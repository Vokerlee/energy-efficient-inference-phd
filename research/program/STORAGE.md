# Storage protocol

[Argument](README.md) · [Current state](PLAN.md) · [Repository checks](../../CONTRIBUTING.md)

## Canonical locations

| Material | Authoritative location | Minimal link to maintain |
|---|---|---|
| Motivation, ideas and relationships | [Map](README.md), [idea register](IDEAS.md) | Stable idea ID, relationship, discriminating question |
| Scientific reasoning process | [Research protocol](RESEARCH.md) | Reference the rule rather than copying it |
| Cumulative answers | [Assessment](ASSESSMENT.md) | Stable answer, evidence, remaining objection and reviewed-through marker per question |
| Group conclusions | [Series](SERIES.md) | Conclusion, evidence, defense impact, limits, status and reopening condition |
| Current task | [Plan](PLAN.md) | One focus linked to the cumulative answer, independent of the latest local result |
| Change in a conclusion | One of [V1](history/V1.md), [V2](history/V2.md), [V3](history/V3.md), [V4](history/V4.md), [V5](history/V5.md) | Stable ID, change, limit, source, condition for returning |
| Derivation or algorithm | [Notes](../../notes/README.md) | PDF and TeX, assumptions, derivation and evidence scope |
| Prior work | [Literature](../../literature/README.md) | Canonical card, primary source and relevant comparison |
| Empirical evidence | [Experiment index](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/guide/README.md) | Dated record, control, outcome, provenance and one topic row |
| Implementation | [Operator map](https://github.com/Vokerlee/tensor-inference-engine/blob/b25c302f04d732205f2e28c765002dba86e78749/docs/README.md) | Contract, source, reference and tests |

## Recording a change

1. Put each fact at the lowest applicable layer. A new measurement belongs in
   the experiments repository. A reusable primitive belongs in the engine.
   Keep the claim, derivation and interpretation here. Preserve prior URLs
   and use immutable experiment revisions in notes and application guides.
2. Place an essential step of the main proof in **core**, a transferable
   argument in **supporting**, or a bounded case in **others** under one
   topic. Add both source and compiled output to the closest index. Update
   the methods or results path if the claim changes. Follow the
   [full checklist](../../CONTRIBUTING.md). Do not duplicate raw results.
3. When the answer changes, append a decision to the relevant history page.
   Use the next sequential heading, for example `## V2-003`. Keep the prior
   entry intact. Explain the changed premise, supported conclusion and
   limit. Link primary evidence and name a concrete condition for returning.
   Correct a mistaken conclusion in a subsequent entry. Git preserves earlier
   plan text. A run, a command or a new chat does not warrant a history entry.
4. Update the affected group conclusion. Change the cumulative answer only
   if its claim, evidence, scope or remaining objection changes. Review at
   most three new history decisions before updating its reviewed-through
   marker, even if the answer remains unchanged. Keep one current task
   linked to that answer. History is evidence, not the current research queue.
   Local session state may track unfinished work. Reconcile it against this
   plan before resuming. Never publish personal logs, credentials or private
   machine details.
5. Check references from the entry point, regenerate affected indexes and
   run the checks in the owning repository. Keep one coherent change per
   commit and PR. Update dependency pins only for a reproduction need.
   An index link alone does not justify changing a reproduction pin.

## Reading after a break

Start with the plan and cumulative assessment, then one group conclusion.
Use a single matching note, case or contract next. Consult a full archive only for an unresolved
question about its assumptions or provenance. For a fresh checkout the
committed plan, assessment and groups provide the entry point. A private checkpoint
can carry uncommitted changes, job IDs and the current session boundary.

## When a conclusion changes

Follow **record → topic finding → cross-topic synthesis → current answer**.
At each level ask whether the statement, its scope or the decision changes.
Stop at the first unaffected level. A new measurement within the old scope
usually changes only its record. Cite the revision supporting a claim.

The active map may drop a superseded group. Before removing its direct
link, record the old group report at its exact revision, what was rejected
or deferred, why, and the condition for returning in the relevant question
history. Retain the report, earlier controls, note source and citations.
Use the [experiment register](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/limitations-and-negative-results.md#superseded-interpretations)
for case-level exclusions. A retired conclusion should remain discoverable
without occupying the opening summary.

## Bounded retrieval

From the repository root, use just the command matching the need.

```sh
python3 research/navigate.py
python3 research/navigate.py --resume
python3 research/navigate.py --question V2
python3 research/navigate.py --series service
python3 research/navigate.py --history GRN
python3 research/navigate.py --synthesis resources
python3 research/navigate.py --notes --level supporting graphs
python3 research/navigate.py --evidence winograd
```

The first response is limited to 1,500 characters. The
[resume skill](../../.agents/skills/phd-resume/SKILL.md) uses `--resume`
to include the cumulative answer within 3,000 characters. Each synthesis
section stays within 2,000 characters. History defaults to one
entry and list queries to four matches. Use an offset for more results.
The plan stays under 4,000 characters. Move superseded details to the
question history, never to an accumulating startup summary.

## Keeping derivations readable

The existing long collections retain their paths and anchors. Correct their
claims in place when necessary, but do not append new sections to a program
document already over 800 lines. New derivations use a focused linked page
under `research/program/derivations/`, at most 12,000 characters, with
**Series**, **Status**, **Basis** and **Limit** fields. The series link must
point to its group in SERIES.md. Publish a coherent result rather than
splitting one argument into arbitrary small pages. Mature reusable theory
still belongs in indexed LaTeX notes with compiled PDFs.

Changes to a derivation or a decision history must be accompanied by an
updated group summary. If its conclusion does not change, explain the
limited evidential addition there without claiming dissertation progress.
Keep raw measurements and their group reports in the experiments repository.
The code checks grouping, size and preservation, not scientific importance.
