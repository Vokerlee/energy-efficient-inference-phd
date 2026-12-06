# Oiso: Outlier-Isolated Data Format for Low-Bit Large Language Model Quantization

- Citation key: `zou2026oiso`.
- Authors: Lancheng Zou; Shuo Yin; Mingjun Li; Mingzi Wang; Chen Bai; Wenqian Zhao; Bei Yu.
- Source: [author PDF](https://www.cse.cuhk.edu.hk/~byu/papers/J160-TCAD2026-Oiso.pdf); [DOI](https://doi.org/10.1109/TCAD.2025.3585023).
- Reading: TCAD45(2),2026; online2025. Primary §§III-D,IV-C,V on2026-12-07; unreproduced.

## Mechanism and comparison boundary

Two shared exponents and aligned subblocks keep outliers and ordinary values in one format. Live encoders compare values, OR type bits, reduce exponents and shift mantissas. Tensor thresholds and subblock sizes use calibration; live conversion is genuine hardware work.

Use as a regular-format control against sparse correction queues. Evaluation combines synthesized Chisel modules, a cycle simulator and CACTI, not measured silicon. Runtime threshold discovery, Winograd source reuse and our fixed vector/memory contract are separate questions.
