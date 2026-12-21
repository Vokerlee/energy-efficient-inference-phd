# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-051](history/V2.md#v2-051). Predict an exact late residue from only the available source bits that can affect it.
- **Known.** A dense integer map can have a sparse residue projection. One shared nibble can reduce a constructed checkpoint by two 32 B payload writes.
- **Next.** Identify when the residue projection can be made cheap by the compiler or graph without changing the model outputs.
- **Stop.** A nonzero residue cannot be inferred through an unknown rounded recurrence or a delayed source observation.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-006) | Receiver selection can change both which operand information must arrive and the feasible checkpoint size. | Validate that timing and cost at an independent device boundary. |
| [V2 · Unity](history/V2.md#v2-051) | Low-bit support can be sparse despite dense computation, giving an exact and cheap early receiver observation in a structured class. | Establish practical reachability and finite arithmetic. |
| [V3 · Prediction](history/V3.md#v3-005) | The documented static NVDLA fusion excludes the late-selection premise while preserving a numerical checkpoint. | Establish a real late dependency at a forced release. |
| [V4 · Originality](history/V4.md#v4-002) | The chronological rank is classical. Finite budgets require the reachable output geometry and physically feasible transitions. | Establish originality of a joint selection or construction result. |
| [V5 · Application](history/V5.md#v5-005) | Existing narrow read suffices on a certified subset. A specialized label handles a larger exact domain. | Identify a boundary where compiler-only placement loses the matched deadline. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
