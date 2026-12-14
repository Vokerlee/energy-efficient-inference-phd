# How Many Bits Does it Take to Quantize Your Neural Network?

- Citation key: `giacobbe2020quantizedrobustness`.
- Authors: Mirco Giacobbe; Thomas A. Henzinger; Mathias Lechner.
- Publication: TACAS 2020, LNCS 12079, pages 79–97; DOI `10.1007/978-3-030-45237-7_5`.
- Primary source: [institutional author manuscript](https://research-explorer.ista.ac.at/download/7808/7893/2020_TACAS_Giacobbe.pdf).
- Focused reading, 2026-12-14: Sections 2–3 and Section 4 encoding discussion; solver, proofs and experiments not reproduced.

## Existing result

Constructs fixed-point networks whose robustness and vulnerability are
nonmonotonic across precision choices. Real-valued verification need not
transfer to a quantized implementation. Its bit-vector formulation represents
the specified finite computation, with enough intermediate width to avoid
overflow in the declared model.

## Research consequence

Nonmonotonic decisions or robustness under increasing precision are established
phenomena. A grouped-FP32 accumulation construction must therefore state its
additional content, such as a fixed normal-BF16 producer, unchanged operands
and a particular observable family, rather than claim this general phenomenon.
The inspected integer sum reassociation is not permission to reassociate
rounded floating-point accumulation. Runtime, hardware and whole-system claims
need their own contracts.
