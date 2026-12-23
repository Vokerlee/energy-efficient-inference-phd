# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5) · [Spatial admission](../results.md#spatial-admission). Does the extra live state change useful matrix work on an actual image or video graph?
- **Known.** SDXL has a partial channel release. For the proposed scale, the spatial arrangement of crossings and known weights determine whether extra prefixes fit. The archive has shape and BF16 schedule evidence only.
- **Next.** Before implementing hardware or collecting activations, check whether a compiler can admit the same useful work with independent widths, partial rows and earlier reductions. Identify the minimum deployment evidence that would distinguish the paths at matched output and cost.
- **Stop.** If the best ordinary path covers the useful window, drop this device proposal. Otherwise require a real joint distribution of masks and weights and a completion comparison. Avoid further invented layouts.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Late read limits can force storage beyond source size. | Separate physical access from computation limits. |
| [V2 · Unity](ASSESSMENT.md#v2) | Late demand changes the optimal arithmetic record. | Verify arithmetic and input assumptions on a domain graph. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Common preparation couples the reader subspaces. | Distinguish the shared decision from offline coding. |
| [V5 · Application](ASSESSMENT.md#v5) | SDXL admits early Conv2 work under a spatial mask. | Can extra admission shorten completion? |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
