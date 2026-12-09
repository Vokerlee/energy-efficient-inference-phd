# Efficient Residue Number System Based Winograd Convolution

- Citation key: `liu2020rnswinograd`.
- Authors: Zhi-Gang Liu; Matthew Mattina.
- Publication: ECCV 2020; arXiv:2007.12216v1, 23 July 2020.
- Primary source: [author preprint](https://arxiv.org/abs/2007.12216v1), [full text](https://arxiv.org/pdf/2007.12216v1).
- Reviewed: 2026-12-01. Reading status: **Focused full text, Sections 3–7 and evaluation/conclusion in 8–9**.

## Contribution and comparison boundary

The method evaluates large Winograd transforms in several coprime residue domains, then reconstructs integer convolution outputs. Modular inverses replace rational transform coefficients. Thus large transform ranges need not force wide matrix operands or lossy post-transform clipping. Exactness requires the final signed result to fit the combined residue range.

Each residue adds matrix products, transformed weights and intermediate traffic. The proposed three-modulus INT8 example has a signed reconstruction range of ±7,842,620; it is not an unlimited exact integer accumulator. The reported CPU evaluation includes transformation, modular and reconstruction work. Large tiles amortize the multiple residue products; CPU gains do not establish array energy or feed throughput.

This is a strong existing alternative to lossy integer Winograd, not a new identity. A current-input range bound might select a sufficient residue count, but its novelty and benefit are unestablished. Compare against direct and ordinary integer Winograd at physical K/N, including observer, residue conversion, extra weights, buffering and output reconstruction. Published experiments were not reproduced here.

## Focused revisit: valid residue bases, 2026-12-09

Section 5 explicitly requires each modulus to be coprime to the transform's
denominators. A generic neural RNS base containing powers of 2 or 3 cannot
therefore be substituted into its rational Winograd transform unchanged.
The F(4,3) matrices in Section 4 also fix a consistent sign convention between
the input transform and the integer-scaled weight transform; independently
mixing conventions fails exact convolution.

Reconstruction must cover the actual output interval, not merely the range of
one input product. Prepared layer precision and current-input residue admission
are different mechanisms. Neither denominator compatibility nor a range guard
alone establishes a new algorithm or a useful hardware saving.
