# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5) · [Proof and construction](../results.md#late-activation-scale). Can a late activation scale justify a dedicated signed accumulation path on a local image or video workload?
- **Known.** With one bank and no extra traffic, early projection cannot cut worst-case late panel reads in the stated model. A second narrow sum changes the feasible schedule. The storage proof alone gives no latency result.
- **Next.** Identify an actual producer and matrix consumer where the unresolved scale delays issue. First try to eliminate that delay by producer-side reduction or scheduling. Compare the remaining window with waiting, two width-matched sums and concurrent correction at the same final output, ports and total traffic.
- **Stop.** Reject this application if no window survives or ordinary paths dominate. Otherwise report the resource boundary and predicted decision before testing. The defense needs an implemented solution with results for a defined class.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Late read limits can force storage beyond source size. | Separate physical access from computation limits. |
| [V2 · Unity](ASSESSMENT.md#v2) | Late demand changes the optimal arithmetic record. | Verify arithmetic and input assumptions on a domain graph. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Common preparation couples the reader subspaces. | Distinguish the shared decision from offline coding. |
| [V5 · Application](ASSESSMENT.md#v5) | Late-scale correction trades state for weight access. | Establish a useful scheduling window on a real graph. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
