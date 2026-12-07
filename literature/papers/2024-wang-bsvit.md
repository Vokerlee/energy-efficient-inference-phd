# BSViT: A Bit-Serial Vision Transformer Accelerator Exploiting Dynamic Patch and Weight Bit-Group Quantization

- Citation key: `wang2024bsvit`.
- Authors: Gang Wang; Siqi Cai; Wenjie Li; Dongxu Lyu; Guanghui He.
- Publication: IEEE Transactions on Circuits and Systems I: Regular Papers71(9),4064–4077,September2024; DOI10.1109/TCSI.2024.3426653.
- Source: [publisher record and indexed abstract](https://ieeexplore.ieee.org/document/10601322/).
- Reviewed:2026-12-07. **Publisher-indexed abstract and primary Crossref metadata only**. Direct full-text access unavailable; results not reproduced.

## Screened mechanism and comparison boundary

The abstract describes image-patch-dependent activation precision, weight bit grouping and separate dense/sparse bit-serial paths for least/most significant terms. A hybrid dataflow addresses workload balance. This is relevant prior hardware combining visual activation adaptivity and bit sparsity.

Full text is needed to establish the importance estimator, preparation versus live decisions, precision granularity, exception format and scheduling costs. Do not equate dynamic patch quantization with our current K256-row admission rule, or assume its dense/sparse paths use our I8 code domains. Conversely, neither vision-specific adaptation nor dense-LOW/sparse-HIGH hardware is novel merely because absent from an LLM-only review.

Compare the complete encoding, PE balance, data delivery and quality protocol. Abstract efficiency claims are not target-chip measurements. This paper is distinct from the unrelated2026 spiking model also named BSViT.
