# On the Computational Complexity of Linear Discrepancy

- Citation key: `li2020lineardiscrepancy`.
- Lily Li; Aleksandar Nikolov. ESA 2020, LIPIcs 173, 69:1–69:16;
  DOI `10.4230/LIPIcs.ESA.2020.69`.
- [Publisher paper](https://drops.dagstuhl.de/storage/00lipics/lipics-vol173-esa2020/LIPIcs.ESA.2020.69/LIPIcs.ESA.2020.69.pdf).
- Reviewed 15 December 2026: definitions, Section 4.1/Lemma 8 and
  Theorem 3 proof; Theorem 4 statement and algorithm opening;
  Theorem 5 statement. Complete later proofs and implementation not reproduced.

## Existing apparatus and research boundary

Linear discrepancy optimizes rounding for each fractional input, then takes
its worst case. The one-row quantity admits an efficient algorithm through
consecutive subset-sum gaps. Exact optimum rounding for one prescribed input
is a different, hard problem. The bounded-row extension retains coefficient
magnitude assumptions.

This is a strong baseline for distinguishing a uniform guarantee from a
pointwise optimum. Comparing two prescribed activation quantizers under an
observed code pattern has different quantifiers and geometry; that difference
alone is not novelty. The largest consecutive subset-sum gap is not the
smallest nonzero signed sum. No hardware throughput or energy follows.
