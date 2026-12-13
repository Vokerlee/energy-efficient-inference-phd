# SparQ Attention: Bandwidth-Efficient LLM Inference

- Citation key: `ribar2024sparqattention`.
- Authors: Luka Ribar; Ivan Chelombiev; Luke Hudlass-Galley; Charlie Blake; Carlo Luschi; Douglas Orr.
- Version: arXiv2312.04985v6,4September2024.
- Source: [primary text](https://arxiv.org/html/2312.04985v6).
- Reviewed13December2026: Section3 mean-value reallocation and Section4 Algorithm1/transfer ledger. Benchmarks/code not reproduced. Distinct from Shomron's2021 SPARQ quantizer.

## Existing mechanism and boundary

Already reallocates omitted attention mass to a maintained mean value vector.
The deployed selector estimates retained mass from a reduced-query scan, then
mixes selected-token attention with the mean. This is not an exact certificate
for arbitrary discarded contributions.

Missing-mass mean compensation is therefore established prior. A downward
probability quantizer with centroid restoration is not novel solely because
it redistributes missing positive mass. Mean updates, scans, gathers and retained
keys remain paid work. The paper targets bandwidth-limited decoding; its
transfer savings do not establish compute-bound prefill or systolic energy gains.
