# Error Analysis of ZFP Compression for Floating-Point Data

- Citation key: `diffenderfer2019zfperror`.
- Authors: James Diffenderfer; Alyson Fox; Jeffrey Hittinger; Geoffrey Sanders; Peter Lindstrom.
- Publication: SIAM Journal on Scientific Computing41(3),A1867–A1898,2019; DOI `10.1137/18M1168832`.
- Primary: [pinned arXiv1805.00546v3](https://arxiv.org/html/1805.00546v3),11February2019.
- Reviewed:2026-12-13; Sections1–2,4.2/Proposition9,4.9 operator composition, Section5/Theorem18 and the fixed-accuracy transition. Supporting bit-space lemmas, remaining transform proofs, codec code and experiments were not independently audited.

## Established apparatus

Defines compression stages as operators on binary representations and composes
their errors. The floating-to-block-floating conversion uses a shared exponent
and truncation toward zero; conversion back adds another finite-precision
obligation. The codec bound includes transform and bit-plane effects, with
conditions on retained planes for the stated inverse-transform treatment.

## Relevance and boundary

Bit-level error analysis, shared-exponent conversion and compression error
contracts are established mathematical tools. A scalar quantizer guarantee
cannot silently cover a transformed codec or repeated simulation updates.
The inspected bounds concern a declared codec applied to an input; they do
not establish exact error extrema over uncertain source-word intervals for
a least-covering nearest-even scale selector. That distinction alone proves
neither novelty nor practical value of a different observer.

Compare the [zfp documentation contract](2026-llnl-zfp-error-contracts.md) and
[ZFPe hardware simplification](2022-lim-zfpe.md) without transferring their
different error guarantees.
