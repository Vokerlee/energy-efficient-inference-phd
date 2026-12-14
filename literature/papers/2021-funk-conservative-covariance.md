# Conservative Quantization of Covariance Matrices with Applications to Decentralized Information Fusion

- Citation key: `funk2021conservative`.
- Christopher Funk; Benjamin Noack; Uwe D. Hanebeck.
- Sensors 21(9), 3059, 2021; DOI: `10.3390/s21093059`.
- [Primary open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8125543/).
- Reviewed 14 December 2026: Section 3, Section 4 opening and Section 4.1
  through Theorems 1–3. Later algorithms, simulations and supplementary code
  were not independently audited or reproduced.

## Existing principle and transfer boundary

The paper quantizes covariance matrices while preserving a conservative
positive-semidefinite upper bound. Its inspected construction rounds
off-diagonal entries and raises diagonal entries enough to cover their
rounding errors. Diagonal dominance supplies the sufficient PSD condition.

Preserving a downstream uncertainty contract during compression is therefore
existing work, as is this use of diagonal dominance. The object being
quantized is a covariance matrix. This is different from comparing two
deterministic activation quantizers under a fixed receiving matrix. A shared
matrix inequality does not establish equivalence of those questions or
transfer their constants and necessity claims.
