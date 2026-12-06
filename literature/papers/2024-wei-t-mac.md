# T-MAC: CPU Renaissance via Table Lookup for Low-Bit LLM Deployment on Edge

- Citation key: `wei2024tmac`.
- Authors: Jianyu Wei; Shijie Cao; Ting Cao; Lingxiao Ma; Lei Wang; Yanyong Zhang; Mao Yang.
- Version: arXiv2407.00088v1,25 June2024.
- Source: [primary record](https://arxiv.org/html/2407.00088v1).
- Reviewed:2026-12-06. **Full-text focused reading**, Sections3.1–3.3 and5.6. Results not reproduced.


## Mechanism and comparison boundary

Prepares bit-sliced weight indices offline, then constructs activation-dependent
small-group tables online. Register-resident tables, axis ordering, tiling and
weight interleaving make lookup practical. Mirror symmetry reduces table
length; live table quantization reduces width. Optional fast aggregation adds
another numerical approximation and is evaluated separately.

This is established online table construction, not offline activation values.
Its activation-subset tables indexed by prepared weight bits differ from a
bounded cache of required weight-row sums indexed by live activation carries.
Neither orientation establishes novelty by itself. Charge table construction,
lookups, storage, reductions and numerical changes before comparison.
