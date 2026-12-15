# Instance Complexity and Unlabeled Certificates in the Decision Tree Model

- Citation key: `grossman2020instancecertificates`.
- Tomer Grossman; Ilan Komargodski; Moni Naor. ITCS 2020, LIPIcs 151,
  56:1–56:38. DOI: [10.4230/LIPIcs.ITCS.2020.56](https://doi.org/10.4230/LIPIcs.ITCS.2020.56).
- [Primary PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.56/LIPIcs.ITCS.2020.56.pdf).
- Focused reading, 15 December 2026: Introduction/Definition 1.1,
  Definitions 2.2–2.8 and Example 3.3/proof. Later results not audited;
  no implementation or proof execution.

## Mechanism and comparison boundary

Instance-optimality compares each input's query cost with a competing correct
algorithm that has a hint. Certificate complexity can be much smaller than
discovery cost; the OR example precludes deterministic instance optimality
against that comparator. Correctness is still required on every input,
including when a hint is wrong.

This is direct prior for distinguishing a cheap numerical witness from a cheap
method of finding it. Hardware hints need explicit acquisition and validation
costs. Bit-query complexity does not by itself price streaming observation,
native vector service or a statistical accuracy guarantee.
