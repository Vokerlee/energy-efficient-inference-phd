# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Critical prediction](ASSESSMENT.md#v3). Can the proposed operand path save exposed service over an ordinary vector copy and a compiler with the same storage?
- **Known.** [The joint result](../results.md#operand-residency) derives a placement and rules out a simultaneous optimum for fixed partitions. The guaranteed traffic advantage shrinks when the compiler interleaves groups.
- **Next.** Try to falsify the joint bound independently. Price the controls at identical codes, count both storage endpoints and test whether the proposal changes the resource that determines completion.
- **Stop.** If the benefit disappears with a legal staged copy or compiler order, retain the allocation rule and withdraw the hardware recommendation. Do not collect another model trace to confirm a placement.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Arithmetic order can reverse the panel traffic decision. | Include the constraints on upstream delivery. |
| [V2 · Unity](ASSESSMENT.md#v2) | Shared inputs pin memory until the last sum starts. | Verify the actual producer and arithmetic contract. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The frozen LTX test favors retention over correction. | Check generality beyond one clip and resource model. |
| [V4 · Originality](ASSESSMENT.md#v4) | Common preparation couples the reader subspaces. | Distinguish the shared decision from offline coding. |
| [V5 · Application](ASSESSMENT.md#v5) | Source retention can outperform keeping every intermediate. | Can a staged transfer remove the need for a new path? |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
