# Outlier Suppression+: Accurate quantization of large language models by equivalent and effective shifting and scaling

- Authors: Xiuying Wei and colleagues. EMNLP 2023, pp. 1648–1665.
- Citation key: `wei2023outliersuppressionplus`.
- [Primary paper](https://aclanthology.org/2023.emnlp-main.102.pdf).
- Focused reading, 21 December 2026: Sections 4.1–4.2, 5.1 and deployment discussion. No reproduction.

## Relevant result

Channel shifts and scales are migrated into subsequent linear and residual
paths. Transformation parameters use data before calibration and deployment.
This is a direct comparator for proposed activation recentering.

## Limit of the comparison

The reviewed mechanism establishes equivalent transformations, not a
joint minimum for live correction state and physical service in our declared
multi-reader model. That distinction alone does not establish novelty.
