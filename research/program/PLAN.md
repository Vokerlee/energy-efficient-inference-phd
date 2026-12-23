# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). When can an accelerator benefit from lending input storage to partial sums?
- **Known.** [Split stores](../results.md#separate-store-prices) interact at first completion. [Staged copies](../results.md#staged-operands) can meet direct deadlines. The [tested selector](../results.md#gate-dependent-choice) fails the rounded objective.
- **Next.** Compare lending with the best fixed split across graph phases at equal bytes, ports and arithmetic. Include handover service and the strongest ordinary schedule.
- **Stop.** Require a strict service gain after handover or an equivalence construction. A smaller program count alone is insufficient.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Arithmetic order can reverse the panel traffic decision. | Distinguish the joint minimum from existing traffic models. |
| [V2 · Unity](ASSESSMENT.md#v2) | The receiver can select which group to preserve at constant general traffic. | Validate the receiver beyond a uniform error box. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The gate bound succeeds, the rounded selector fails. | Prove two reachable cases really need different choices. |
| [V4 · Originality](ASSESSMENT.md#v4) | Pooled and additive store summaries lose the completion cost. | Isolate the schedule contribution at matched assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | Source retention can outperform keeping every intermediate. | Justify a hardware change beyond the staged control. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
