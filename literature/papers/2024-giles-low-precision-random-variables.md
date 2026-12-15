# Rounding Error Using Low Precision Approximate Random Variables

- Citation key: `giles2024lowprecisionrandom`.
- Michael B. Giles; Oliver Sheridan-Methven. SIAM Journal on Scientific
  Computing 46(4):B502–B526, 2024. DOI `10.1137/23M1552814`.
- [Oxford record and accepted manuscript](https://ora.ox.ac.uk/objects/uuid%3A6b5c9aa4-4709-49fa-b126-711ae88e637c).
- Reviewed 15 December 2026: accepted manuscript Assumption 2.1, Model 2.1,
  its stated justification limits, Lemma 2.6 and Section 3/Lemma 3.1;
  earlier arXiv:2012.09739v1 introduction also inspected. The versions are
  distinct. Complete proofs, implementation and experiments not reproduced.

## Existing apparatus and transfer boundary

Two- and four-way error analysis with low-precision random-variable
approximations is established. Its Euler–Maruyama model separates a larger
martingale error from a smaller potentially systematic term. The justification
uses approximations; this is not a universal zero-mean law for deterministic
nearest rounding. The four-way result relies on the specified coupling and
regularity. An adaptive matrix controller requires its own state and threshold
analysis. Four executions alone supply neither novelty nor cheaper validation.
