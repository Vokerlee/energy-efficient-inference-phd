# Combinatorial Ski Rental Problem: Robust and Learning-Augmented Algorithms

- Citation key: `li2025combinatorialrental`.
- Authors: Ziwei Li; Bo Sun; Zhiqiu Zhang; Mohammad Hajiesmaili; Binghan Wu; Lin F. Yang; Yang Gao.
- Version: NeurIPS2025,volume38; DOI10.52202/085713-4014.
- Source: [primary record/text](https://papers.neurips.cc/paper_files/paper/2025/hash/ae3e173398d6e43fea63cbcc16fbaa98-Abstract-Conference.html).
- Reviewed:2026-12-09. Publisher abstract and indexed primary-PDF excerpts from Sections1/2.1–2.3/3.2. Direct PDF retrieval failed; this is not a complete full-text reading. Proofs and artifact not reproduced.

## Mechanism and comparison boundary

SOAC chooses purchase timing and purchase paths for combinatorial ski rental;
LA-SOAC adds predictions. The inspected Section2.1 assumes additive rental
rates and submodular purchase costs, known before online decisions; the
unknown season horizon drives the uncertainty. The text discusses extension
to submodular rentals. Section1 distinguishes its non-upgrading purchases
from [the upgrading model](2020-zhang-combinatorial-ski-rental.md).

This is a relevant baseline for materializing bundles of prepared kernels;
joint purchases, timing and prediction-robust control are not novel by
themselves. Live activation-dependent service costs, bank eviction/reload,
bounded argument memory and the cost of obtaining those service observations
must be mapped separately. The inspected setting does not establish a
hardware-feasible current-source controller, but that is a limited reading
boundary, not proof of absence throughout the work or of a new contribution.
Do not import an optimality claim without the exact information, purchase
and rental assumptions.
