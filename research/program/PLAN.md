# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can the required numerical distinctions, compact storage and an executable reader be demonstrated for one graph?
- **Known.** [Release bounds](../results.md#early-group-release) price repeated BF16 work for residual decoders. [Exact FP4 storage](../results.md#scale-storage-and-access) fits ordered regions on a different SANA archive. These facts do not add up to a speedup.
- **Next.** Pick the consumer first. Establish which values it observes, whether they can be stored in its actual order, and whether the compiler can already meet the same demand.
- **Stop.** A new packing result without a receiver constraint, or a different graph supplying each premise, cannot justify a hardware proposal.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The need for late address control depends on the observable tensor. | Allow state shared across targets. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded final tensor prices retention and adaptive rereads. | Price a change of representation. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The BF16 storage prediction holds for a trained suffix. | Establish reachability or narrow the interface. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact FP4 width changes with scale support and access. | Price the same layout in software. |
| [V5 · Application](ASSESSMENT.md#v5) | A residual bypass determines the checkpoint choice. | Include headers and working storage. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
