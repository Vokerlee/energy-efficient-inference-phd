# Floating-Point Neural Networks are Provably Robust Universal Approximators

- Citation key: `hwang2025floatinterval`.
- Authors: Geonho Hwang; Wonyeol Lee; Yeachan Park; Sejun Park; Feras Saad.
- Publication: CAV2025, LNCS15932,301–326; DOI10.1007/978-3-031-98679-6_14.
- Sources: [conference primary text](https://link.springer.com/chapter/10.1007/978-3-031-98679-6_14); [extended version](https://arxiv.org/html/2506.16065v2).
- Reviewed14December2026: focused Section2.3 semantics, Section3 conditions and Theorem1 statement, Section3.3 comparison, Section4 Definitions1–4 and Theorems2–3 statements/proof sketches. Full constructive proofs, appendices and software not independently audited or reproduced.

## Existing theory and transfer boundary

The paper establishes interval universal approximation for floating-point
networks, including identity activations. It also gives an interval-completeness
result for straight-line floating-point addition/multiplication programmes.
Thus a generic real-versus-native expressivity distinction already has a
substantial theory; rounded affine computation is not simply real affine
computation with small perturbations.

Its interval semantics encloses native operations using nearest rounding,
whereas outward-rounded real interval arithmetic has a different target.
Domain, activation and exceptional-value premises remain essential.

These are existence results, not compact retained-state constructions, cheap
controllers or accelerator cost guarantees. An explicit restricted range/depth,
margin and information tradeoff needs comparison with this theory; an arbitrary
native programme's expressiveness is insufficient novelty by itself.
