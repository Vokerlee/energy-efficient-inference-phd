# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-038](history/V2.md#v2-038). Derive where early receiver output reduces simultaneous state and how update service constrains the design.
- **Known.** Live rank is exact at static cuts of a one-pass linear receiver. A local streaming Winograd inverse requires four spatial accumulator vectors and direct updates write 36 destinations per tile.
- **Next.** Decide whether a different factorization or receiver interface can meet the same numerical contract at lower combined cost.
- **Stop.** A state count with unconstrained transition service cannot certify a buffer size or device choice.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-003) | Causal restriction can remove graphs without comparing their cost curves. | Find physical families with a verified restriction or a sharp failure of one. |
| [V2 · Unity](history/V2.md#v2-038) | Outstanding receiver dependence predicts unavoidable live state and concrete update traffic. | Bound transition cost and finite arithmetic jointly. |
| [V3 · Prediction](history/V3.md#v3-004) | Exact source prefix and full-service timings are available within fixed archived calendars. | Validate a robust joint choice at matched finite accuracy. |
| [V4 · Originality](history/V4.md#v4-001) | No priority claim for the overall framework. | Compare one precise guarantee with the closest method on the same domain. |
| [V5 · Application](history/V5.md#v5-001) | Separate observation can consume the entire benefit. | Derive a device choice and its failure region. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
