# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V4** · [Cumulative answer](ASSESSMENT.md#v4). What does the [recovery law](../results.md#arithmetic-recovery) add to existing bilinear complexity and preprocessing results?
- **Known.** Full-tile counting is established. The argument here prices arbitrary smooth retained state, irregular remaining outputs and a late choice of one row. Frozen coefficients bypass the model.
- **Next.** Try to derive the two storage optima from the closest existing results under identical operands, preprocessing freedom and deadlines. Test the proof against a stronger legal decoder. Identify the exact step still needed or the reduction that subsumes it.
- **Stop.** Record one defensible mathematical distinction or a precise equivalence. Return to the architectural decision. Avoid a general literature survey and further tile examples.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Late read limits can force storage beyond source size. | Separate physical access from computation limits. |
| [V2 · Unity](ASSESSMENT.md#v2) | Late demand changes the optimal arithmetic record. | Verify arithmetic and input assumptions on a domain graph. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Fixed-set placement reduces to caching and joint storage. | Isolate the retained-state result from existing bilinear complexity. |
| [V5 · Application](ASSESSMENT.md#v5) | A common caption rules out independent LTX refinement planes. | Compare retention with the cost of regeneration. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
