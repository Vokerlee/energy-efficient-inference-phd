# HALO: Hybrid Systolic Arrays via Logical Partitioning for Acceleration of Complex-Valued Neural Networks

- Citation key: `yi2025halo`.
- Authors: Ji Yeong Yi; Eunbi Jeong; Sung Hee Yum; Jane Rhee; Sangun Choi; Gunjae Koo; Yunho Oh; Myung Kuk Yoon.
- Source: [institutional abstract and metadata](https://pure.korea.ac.kr/en/publications/halo-hybrid-systolic-arrays-via-logical-partitioning-for-accelera/); IISWC2025,206–218, DOI10.1109/IISWC66894.2025.00026.
- Reviewed:2026-12-08. Institutional abstract/metadata; full circuit and mode-selection implementation unread. Not reproduced.

## Mechanism and comparison boundary

Partitions one systolic array into logical subarrays for concurrent complex-GEMM sub-operations. The abstract distinguishes Half Mode, reducing redundant fetches, from Quad Mode, emphasizing utilization, and describes per-layer mode selection.

This is direct architectural prior for jointly considering complex products, PE utilization and data movement. A claim based only on array partitioning or choosing a complex execution mode is already insufficient. Compare actual ports, operand sharing, numerical formats, buffer costs and selector inputs after reading the full mechanism. Its reported performance/energy-delay results cannot be transferred to another fixed-width interface.
