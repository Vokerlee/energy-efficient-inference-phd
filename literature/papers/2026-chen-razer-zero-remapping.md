# RaZeR: Pushing the Limits of NVFP4 Quantization with Redundant Zero Remapping

- Citation key `chen2026razer`.
- Yuzong Chen, Xilai Dai, Jake Hyun, Chi-Chih Chang, Wonsuk Jang, Yuheng Wu, Thierry Tambe, Jae-sun Seo and Mohamed S. Abdelfattah. [Primary preprint, version 4](https://arxiv.org/html/2501.04052v4), December 2026.
- Reading scope. Format redundancy, special-value selection and the decoder description in Section 4. No reproduction of training or hardware estimates.

## Role

The two zero encodings in E2M1 already have a use in quantization. RaZeR reassigns one to an additional value and uses redundant scale information to select it. Its activation and weight paths have different selection budgets.

The [scale storage calculation](../../notes/core/when-four-bits-can-include-the-scales.pdf) retains the original numerical grid and numbers tuples of canonical digits. The counting advantage disappears if the receiver needs sixteen distinct element states. A remapped code and a stored scale cannot both spend the same redundancy.
