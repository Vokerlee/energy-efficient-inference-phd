# Optimal and Approximate Adaptive Stochastic Quantization

- Citation key: `benbasat2024quiver`.
- Authors: Ran Ben Basat; Yaniv Ben-Itzhak; Michael Mitzenmacher; Shay Vargaftik.
- Publication: NeurIPS37, 94265–94291, 2024; [conference record](https://proceedings.nips.cc/paper_files/paper/2024/hash/ab6a2c6ee757afe43882121281f6065c-Abstract-Conference.html).
- Source: [primary paper](https://papers.neurips.cc/paper_files/paper/2024/file/ab6a2c6ee757afe43882121281f6065c-Paper-Conference.pdf).
- Reviewed: 2026-12-11. Full-text focused reading of Sections 1–2, Algorithms 1–2, Section 6/Lemma 6.1 and the discussion/Appendix K. Remaining proofs and experiments were not audited or reproduced.

## Mechanism

QUIVER chooses stochastic quantization levels for the supplied vector.
Sorted-input dynamic programming uses SMAWK and constant-time interval costs;
its stated time is O(sd), for d entries and s levels. Sorting adds cost.
Approximate QUIVER searches a discretized level grid using cumulative counts,
first moments and second moments. Weighted inputs are explicitly supported.
Lemma 6.1 compares 2s−2 discretized levels with s optimal levels; do not
present that bound as a same-bit-width guarantee.

## Source and comparison boundary

Read-only inspection at [commit e1886160](https://github.com/ranbenbasat/QUIVER/tree/e1886160b58bf279117f0779744a19c019fca8da)
covered README, ExactQUIVER.h, ApproxQUIVER.h and defs.h. Exact and approximate
weighted variants exist; the accelerated weighted combination is rejected.
The approximate constructor takes its range from the first/last inputs:
unsorted use still requires a valid range/caller contract. No code ran.

This is current-input adaptation with an implementation, not merely offline
network calibration. Generic weighted variance minimization is already prior
art. Arbitrary decoded levels are not automatically uniform INT codes for
the matrix array. Decoder, RNG, statistics, buffering and decision latency
must be paid. Source MSE does not alone establish receiving or network quality;
no target-array energy improvement is inferred here.
