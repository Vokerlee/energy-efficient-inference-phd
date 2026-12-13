# zfp fixed-accuracy and representation contracts

- Citation key: `llnl2026zfperrorcontracts`.
- Source: [zfp 1.0.1 FAQ](https://zfp.readthedocs.io/en/release1.0.1/faq.html).
- Reviewed: 2026-12-13; focused primary documentation, Q17 and Q22.
- Date denotes access, not a 2026 software release. No codec experiment reproduced.

## Established boundary

Q17 distinguishes finite representation error from a requested tolerance;
reversible mode is the exact-reconstruction control. Q22 explains binary
bit-plane tolerance selection and conservative allowance for inverse transforms.

## Research relevance

Separate scalar-grid admission, block representation and transformed output
accuracy. A local quantizer certificate cannot silently cover transform
arithmetic. These documentation sections do not establish native BF16-to-INT
selection costs or a matrix-feeder implementation. Compare with the existing
[ZFPe hardware review](2022-lim-zfpe.md), which has a different error contract.
