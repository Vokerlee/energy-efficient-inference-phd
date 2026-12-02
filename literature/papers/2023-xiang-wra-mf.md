# WRA-MF: A Bit-Level Convolutional-Weight-Decomposition Approach to Improve Parallel Computing Efficiency for Winograd-Based CNN Acceleration

- Citation key: `xiang2023wramf`.
- Authors: Siwei Xiang; Xianxian Lv; Yishuo Meng; Jianfei Wang; Cimang Lu; Chen Yang.
- Publication: Electronics 12(24),4943,2023; DOI:10.3390/electronics12244943.
- Primary source: [publisher full text](https://www.mdpi.com/2079-9292/12/24/4943).
- Reviewed: 2026-12-02. **Focused full-text reading: Sections 3–5**; earlier abstract-only access superseded.

## Contribution and relevance

Combines F(2,3) with transformed-weight bit decomposition, shared shifts
and additions. Eight-bit weights become ten-bit transformed coefficients.
Comparator banks route activations to bit-position accumulators. Operation
comparisons include transforms and increased additions; multiplication
removal is not free. The VGG16 FPGA evaluation leaves fully connected
layers and softmax in software.

## Comparison boundary

Relevant precedent for trading multipliers against routing, state and
additions. It does not evaluate our joint F2/SFC46 code-bank representation
with independent scales. FPGA DSP savings do not establish energy savings
for a fixed INT8 array or photonic backend. No reported results reproduced.
