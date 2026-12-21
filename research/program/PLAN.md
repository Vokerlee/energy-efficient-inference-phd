# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-052](history/V2.md#v2-052). Derive common finite state from the live receiver graph.
- **Known.** Exact convolution differences admit a 104-bit tile codec for a particular receiver family. Shared-map overlap can erase the entire fixed-bit saving.
- **Next.** Characterize how adding an anchor reader or changing which edges remain live alters the exact physical checkpoint.
- **Stop.** A tile-local quotient does not determine the live footprint of overlapping windows.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-006) | Receiver selection can change both which operand information must arrive and the feasible checkpoint size. | Validate that timing and cost at an independent device boundary. |
| [V2 · Unity](history/V2.md#v2-052) | A graph quotient predicts a common finite record and explains why overlap can erase tile-local savings. | Determine the actual cut obligations and service on a representative receiver family. |
| [V3 · Prediction](history/V3.md#v3-006) | An archived reversible representation confirms the distinction between state capacity and preparation latency. | Verify a full schedule with an actual release change. |
| [V4 · Originality](history/V4.md#v4-002) | The chronological rank is classical. Finite budgets require the reachable output geometry and physically feasible transitions. | Establish originality of a joint selection or construction result. |
| [V5 · Application](history/V5.md#v5-006) | Existing reads can supply an exact residue if both K placement and bank windows permit it. | Price the producer layout and metadata on a real competing route. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
