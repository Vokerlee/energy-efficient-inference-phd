# Rare Computing: Removing Redundant Multiplications from Sparse and Repetitive Data in Deep Neural Networks

- Citation key: `park2022rare`.
- Authors: Kangkyu Park; Seungkyu Choi; Yeongjae Choi; Lee Sup Kim.
- Source: [primary record](https://pure.kaist.ac.kr/en/publications/rare-computing-removing-redundant-multiplications-from-sparse-and/).
- Reviewed:2026-12-08. Author institution abstract and publication metadata; full algorithm/circuit text not read. IEEE Transactions on Computers71(4):795–808; DOI10.1109/TC.2021.3063269.

## Mechanism and comparison boundary

RCA detects repeated data within a finite window using a redundancy-censoring unit and processes grouped values together. The abstract describes both activation- and weight-repetition evaluations, with a dataflow intended to avoid increased operand-read bandwidth.

Live hardware repetition detection is therefore established prior. A claim that equality-based optimization has only software implementations would be incorrect. The accessible abstract does not resolve comparison-unit cost, exact vector coverage, reconstruction arithmetic or fixed-width matrix interfaces; those require the full text. Its reported hardware benefits cannot be transferred to a different workload or memory contract.
