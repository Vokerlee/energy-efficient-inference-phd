# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-030](history/V2.md#v2-030). Test when a graph-derived exact format guarantee changes which lowering can use the fixed transport.
- **Known.** Ranges and congruences compose on exact affine stages. On a declared odd lattice, one Winograd axis can use exact INT8 while two axes cannot use a single eight-bit affine code on the entire domain.
- **Next.** Check a realistic producer contract and compare its valid lowerings at matched receiver accuracy, service and total residency.
- **Stop.** A conditional transport proof establishes neither end-to-end equivalence nor a resource win without the charged complete path.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-002) | Tight bounds for specific decision streams and representative graphs under two ordered budgets. | Derive the resource curves from graph structure. |
| [V2 · Unity](history/V2.md#v2-030) | Some exact formats follow from graph structure before a runtime observation. | Show a useful case under a matched physical and numerical contract. |
| [V3 · Prediction](history/V3.md#v3-002) | Some schedule-specific lower bounds match feasible schedules. | Freeze an architecture prediction before an independent test. |
| [V4 · Originality](history/V4.md#v4-001) | No priority claim for the overall framework. | Compare one precise guarantee with the closest method on the same domain. |
| [V5 · Application](history/V5.md#v5-001) | Separate observation can consume the entire benefit. | Derive a device choice and its failure region. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
