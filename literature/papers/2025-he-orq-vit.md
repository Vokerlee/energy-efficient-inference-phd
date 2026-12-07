# ORQ-ViT: Outlier resilient Post Training Quantization for vision transformers via outlier decomposition

- Citation key: `he2025orqvit`.
- Authors: Xinyu He; Ye Lu; Hang Liu; Cheng Gong; Wenxuan He.
- Source: [primary record](https://doi.org/10.1016/j.sysarc.2025.103530).
- Reviewed2026-12-07: **publisher-indexed excerpts and Crossref DOI metadata; full method/evaluation pending**. No code/results reproduced.

## Mechanism, relevance and limits

Publisher-indexed excerpts describe outlier decomposition for ViT post-training quantization and claim reduced unnecessary dequantization overhead. DOI metadata places the article in Journal of Systems Architecture168, article103530, November2025.

This is a relevant competitor for split outlier handling and for counting reconstruction work, rather than evaluating quantization error alone. Detailed decomposition, calibration, runtime range decisions and hardware state have not been verified here. Do not infer either live adaptation or its absence from the title. No sparse-exception controller, fixed-array schedule or whole-accelerator energy result is established by this partial reading.
