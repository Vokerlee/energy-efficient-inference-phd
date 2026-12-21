---
name: phd-assess
description: Assess dissertation maturity and research drift using fifteen evidence-based criteria. Use for explicit dissertation reviews, spiral reflections, or a proposed change of research direction, not for each local result.
---

# Dissertation assessment

Rubric version 2. Scores describe the current dissertation argument, not
effort, intelligence, publication count or the attractiveness of a topic.
Follow workspace permissions and the research/storage protocols. This skill
does not resume goals, start experiments, change standing rules or authorize
new infrastructure. Keep private evaluation and task selection untracked.

## Read economically

Read the current private handoff when available, then the
[cumulative assessment](../../../research/program/ASSESSMENT.md), one relevant
[group conclusion](../../../research/program/SERIES.md) and a previous
evaluation supplied in the conversation, if available. Follow a proof or report only to resolve
an uncertainty that can change the assessment. Do not rescan all experiments
or fetch new literature merely to fill a scorecard. A missing comparison is
an open issue, not permission to assume novelty.

Use the [series gate](../../../research/program/RESEARCH.md#series-gate) when
recommending the next decision. Keep scientific selection separate from
[storage](../../../research/program/STORAGE.md).

## Scoring convention

Use integer scores from 0 to 10 and state evidence confidence as low,
medium or high. Use **unknown** when relevant evidence is inaccessible or
was not examined; unknown is not zero. Give the highest level supported by
the evidence and obey the criterion-specific ceilings below.

- **0:** a checked record provides no support for this criterion.
- **1–2:** a motivated question or proposal, with little demonstrated support.
- **3–4:** conditional examples or partial arguments; a decisive gap remains.
- **5–6:** a substantive result with stated scope, but a material validation,
  generalization or connection is missing.
- **7–8:** a coherent result supports the dissertation claim, withstands
  relevant alternatives and has evidence covering its stated scope.
- **9–10:** the criterion is supported by a thoroughly scrutinized argument,
  explicit limitations and strong appropriate validation. Ten does not mean
  applicability to every system or that future criticism is impossible.

Scores are a structured expert judgment, not a calibrated measurement.
Do not calculate a headline average. Strong documentation cannot compensate
for missing originality or a missing constructive result.

## Priority of the criteria

**Primary — the scientific foundation:** C01 question and scope, C04
originality, C05 conceptual unity, C06 mathematical substance, C07 proof
correctness, C09 constructive method, C10 structural generality and C13
prediction with independent validation. Choose research by the decisive gap
in this group. Prefer the step that repairs a necessary link in the common
argument, not the easiest score to improve. Current emphasis is conceptual
unity and mathematical substance leading to a constructive general result.

**Supporting — application, justification and verification:** C02 practical
significance, C03 literature analysis, C08 methodology, C11 receiver accuracy,
C12 hardware fidelity, C14 architectural application and C15 reproducibility.
Improving these alone does not establish a stronger scientific foundation.
Undertake supporting work when it is needed to establish or falsify a primary
claim, or when the foundation is ready for its application. Do not create
parallel improvement queues for all criteria.

Supporting does not mean optional or permission to defer correctness. A
novelty claim needs its literature comparison now. A quantization guarantee
needs its receiver contract now. A hardware saving needs its full resource
model now. Missing provenance can invalidate the evidence for a theorem.
These are dependencies of the primary claim, not competing improvement goals.
Keep matrix engines and mixed tensor graphs as the application focus.

A narrower or adjacent scientific problem is a valid outcome of reflection.
Prefer retaining computation graphs and hardware constraints, but do not
preserve the current formulation's breadth merely because work was invested.
Judge generality relative to a justified class and significance within its
application. Narrowing alone neither lowers nor raises a score. Identify
which old claims no longer apply and retain their evidence. A worthwhile
class result still needs more than an isolated implementation improvement.

Report these groups separately. Do not compensate for a weak primary result
with strong supporting scores or an average. Version 2 changes priority and
report grouping only; criterion IDs and scoring thresholds from version 1
remain comparable when the evidence and scope are unchanged.

## Fifteen criteria

| ID | Criterion | What earns 7–8 | Ceiling while the stated gap remains |
|---|---|---|---|
| C01 | Scientific question and scope | A precise falsifiable question, graph/system class, contract and exclusions | At most 4 for a broad aspiration without a testable claim |
| C02 | Practical significance | The problem changes a substantial resource or capability in a justified application regime | At most 4 if relevance rests only on a toy cost or an unpriced bottleneck |
| C03 | Analytical literature review | Primary sources explain assumptions, disagreements, nearest methods and the specific unresolved gap | At most 4 for a catalogue without comparative synthesis; reading count does not establish coverage |
| C04 | Established originality | The precise contribution is distinguished from the closest apparatus under matched assumptions | At most 3 without that comparison; new naming or an absent hardware implementation is insufficient by itself |
| C05 | Conceptual unity | One explicit argument connects mathematical results, numerical choices and architectural decisions | At most 5 for a shared vocabulary or feasibility formulation without the constructive connection |
| C06 | Mathematical substance | A nontrivial theorem or method with assumptions, matching construction or informative bounds | At most 4 if the contribution is only definitions and isolated examples |
| C07 | Correctness and proof scrutiny | The central argument has a complete checked derivation, limiting cases and counterexample search | At most 5 if only selected supporting proofs were read; tests alone do not prove a theorem |
| C08 | Research methodology | Hypotheses, discriminators, controls and stopping rules test the central claim and competing explanations | At most 4 for predominantly post-hoc interpretation without a discriminating design |
| C09 | Constructive method | A procedure derives a useful choice with specified inputs, outputs, work and failure conditions | At most 4 for existence, an unrestricted oracle or exhaustive feasibility alone |
| C10 | Structural generality | The result covers a justified class and explains which structural changes alter it | At most 4 if support is limited to specially constructed cases or fixed orders without a class argument |
| C11 | Numerical and receiver validity | Justified downstream acceptance includes nonlinear/vector operations, rounding and multiple readers where relevant | At most 4 for arbitrary local tolerances without a justified connection to the stated output contract |
| C12 | Physical resource fidelity | The same witness prices storage, movement, compute, observation, recovery and timing | At most 4 when a decisive cost is omitted; modeled ticks must not be reported as measured hardware speed |
| C13 | Prediction and independent validation | A frozen general consequence survives held-out evidence or independent formal scrutiny and the strongest feasible alternative | At most 3 when all evidence developed the claim; many samples of one construction are not independent validation |
| C14 | Derived architectural application | A concrete design choice follows from the theory and has a priced advantage region and failure region | At most 4 for candidate components or optimistic bounds without a complete comparison |
| C15 | Reproducibility and provenance | A reviewer can trace and reproduce central evidence, including negative outcomes and exact assumptions | At most 5 if critical inputs, code, revisions or provenance cannot be recovered |

No criterion requires RTL or a physical chip. Analytical, numerical or
microarchitectural evidence can be sufficient for the matching claim.
C06 measures content, C07 its scrutiny. C10 measures claimed scope, C13
independent support. C03 measures the comparative literature analysis, C04
the established distinction of this dissertation. Do not inflate multiple scores from the same local
experiment without stating what it separately establishes.

## Detect drift

Compare the period since the last evaluation, using grouped conclusions and
only the necessary history. Check both experiments and sequences of small
theorems. Ask which central objection changed, whether the general result
became more constructive, and whether the same obstacle merely moved into
the next task. A chain of correct local lemmas can still be a detour.

Report **advancing**, **mixed** or **drifting**, with two concrete pieces of
evidence and the remaining central objection. Counts of runs, commits,
lemmas, tokens or elapsed hours do not establish scientific progress.
Do not label every intermediate result a detour: identify whether it closes
a necessary dependency of the selected general claim.

## Report and preserve the comparison

Give a table grouped into primary and supporting criteria, with ID/name,
score, confidence, previous comparable score,
supporting evidence and the decisive gap. For each changed score say whether
the cause was new evidence, correction of an earlier assessment or a change
of scope. If the rubric changed, record the old version and treat affected
rows as a new baseline. Never manufacture a numerical trend from differently
defined criteria. If evidence is unchanged, retain the previous score or
explain a correction explicitly.

Finish with the drift verdict, the two or three decisive defense objections
and at most one next discriminating decision. State what a successful result
would change in the cumulative answer. Do not produce fifteen work queues
or optimize the scores instead of doing research.

Report scores in the conversation only. Do not write a scorecard, rating
snapshot, or score history to PLAN.md, a repository or a private file unless
the user explicitly requests saving it. When no comparable previous table
is available, say so instead of reconstructing scores. Preserve scientific
conclusions through the existing assessment and group-summary protocol
without storing the numerical evaluation.

Evaluate research organization, resource use and drift separately from these
fifteen scientific criteria. New protocols alone do not demonstrate improved
control. Manuscript formatting, publication status and administrative defense
readiness are also separate; inspect them only when requested. A weak score
on those dimensions must not be invented from their absence in this review.
