# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Can a trained terminal projection still expose separate groups through a change in normalization statistics?
- **Known.** [A final BF16 output](../results.md#whole-vector-replay) imposes an exact storage decision for constructed coefficients. [Recombination](../results.md#normalization-and-a-projected-skip) can erase intermediate distinctions.
- **Next.** Seek an output contrast robust to the other groups and finite rounding. Separate legal suffix inputs from reachable trained activations. Price rereads only after establishing what must be retrieved.
- **Stop.** A shape match, nonzero weight or numerical difference before the final observation is insufficient. Report when the contrast test is inconclusive.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Label geometry changes packets at fixed width. | Show which classes a deployed graph needs. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded final tensor prices retention and adaptive rereads. | Replace the constructed coefficients. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Trained weights and actual readers remove two guards. | Price a surviving choice on reachable inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact scaling and tolerated answers have different optima. | Price the encoder against legal alternatives. |
| [V5 · Application](ASSESSMENT.md#v5) | Block selection changes a slot under two accuracy obligations. | Establish both obligations and contention in one graph. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
