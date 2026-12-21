# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-077](history/V2.md#v2-077). Test whether real runtime routes share or disagree on a live layout before disclosure.
- **Known.** A one-bit late mode can force a linear number of relocated words. Early mode knowledge or a layout valid for both can avoid this.
- **Next.** Trace one existing route pair and check whether it has equal source cuts, different legal bank layouts, and enough write service to repair their disagreement.
- **Stop.** A shared source held under a common admissible map does not justify a separate mode-sensitive bank interface.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-028) | Exact device-choice conditions distinguish command partitioning from internal publication after pricing producer and receiver overhead. | Identify the cross-graph result and the limits of originality. |
| [V2 · Unity](history/V2.md#v2-077) | Separately feasible modes may lack a common prefix. Late knowledge can require source relocation proportional to live regions. | Find a trace-grounded mode pair and its admissible repair window. |
| [V3 · Prediction](history/V3.md#v3-007) | Existing normalizers require a separate check of inverse accuracy, actual reader obligations and availability. | Verify a full independent device-relevant schedule. |
| [V4 · Originality](history/V4.md#v4-018) | Joint numeric and service certificates give a single-tile construction and explain when late metadata loses its net benefit. | Reconcile contribution scope with existing fusion and test the strongest predictive claim. |
| [V5 · Application](history/V5.md#v5-006) | Existing reads can supply an exact residue if both K placement and bank windows permit it. | Price the producer layout and metadata on a real competing route. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
