# Search Your Block Floating Point Scales!

- Citation key: `gupta2026scalesearch`.
- Authors: Tanmaey Gupta; Hayden Prairie; Xiaoxia Wu; Reyna Abhyankar; Qingyang Wu; Austin Silveria; Pragaash Ponnusamy; Jue Wang; Ben Athiwaratkun; Leon Song; Tri Dao; Daniel Y. Fu; Chris De Sa.
- Version: arXiv2605.12464v1,12May2026; author manuscript.
- Source: [primary text](https://arxiv.org/html/2605.12464v1).
- Reviewed: 2026-12-09. Focused primary reading of Section4, Algorithm1 and Section5.3 overhead context. Released kernels and reported experiments not reproduced.

## Mechanism and comparison boundary

Searches neighboring representable FP8 scale codes for each current NVFP4
block, quantizes/dequantizes under each candidate and selects the smallest
block reconstruction MSE. Thus input-dependent scale search is an existing
algorithm, not merely an offline per-model choice. ScaleSearchAttention combines
this with additional transforms and mixed-precision cache handling.

The objective is block reconstruction, not normalized-output error or a
per-execution receiver-aware certificate. Candidate evaluations and reductions
are paid work; reported quantization overhead is separate from complete
attention throughput. Neither reported GPU latency nor fewer effective bits
establishes target-systolic energy.

Treat this as a strong live-search comparator for any proposed scale adaptation.
A different objective alone is not sufficient novelty: specify the new policy,
available information and implementation cost. The inspected sections do not
instantiate a causal signed-log rounding controller or its bound, but that
limited reading does not establish their absence everywhere.
