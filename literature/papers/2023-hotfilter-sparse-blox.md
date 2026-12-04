# A Hardware-Centric Approach to Increase and Prune Regular Activation Sparsity in CNNs

- Citation key: `hotfilter2023sparseblox`.
- Authors: Tim Hotfilter; Julian Höfer; Fabian Kreß; Fabian Kempf; Leonhard Kraft; Tanja Harbaum; Jürgen Becker.
- Publication: IEEE AICAS2023, pp.1–5; DOI10.1109/AICAS57966.2023.10168566.
- Source: [primary source](https://publikationen.bibliothek.kit.edu/1000161678/152926243).
- Reviewed:2026-12-04. Full-text focused reading: SectionsIII–IV and hardware/evaluation limits.

## Mechanism and comparison boundary

Spex searches per-layer block-pruning thresholds using model/data evaluation and NSGA-II. Sparse-Blox then computes current block sums in hardware, applies those prepared thresholds, and records omitted block addresses in a cache. Matching blocks to the array permits both storage omission and computation skipping. The producer/cache placement is substantive prior art.

Thresholds are prepared, but actual block decisions are input-dependent. Distinguish that online machinery from an autonomous current-code error budget. ReLU-oriented sums also differ from signed-activation norm/error statistics. Area comparisons use Accelergy modeling, not fabricated Sparse-Blox silicon. Reported MAC/memory reductions do not establish another array's energy. This is a hardware comparator, not evidence that all future online extensions are already covered.
