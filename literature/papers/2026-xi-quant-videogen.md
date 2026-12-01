# Quant VideoGen: Auto-Regressive Long Video Generation via 2-Bit KV-Cache Quantization

- Citation key: `xi2026quantvideogen`.
- Authors: Xi, Haocheng and Yang, Shuo and Zhao, Yilong and Li, Muyang and Cai, Han and Li, Xingyang and Lin, Yujun and Zhang, Zhuoyang and Zhang, Jintao and Li, Xiuyu and Xu, Zhiying and Wu, Jun and Xu, Chenfeng and Stoica, Ion and Han, Song and Keutzer, Kurt.
- Source: [primary text](https://proceedings.mlr.press/v306/xi26f.html).
- Reviewed:2026-12-01. Primary PMLR abstract/metadata only; full algorithm/cost review pending.

## Contribution and comparison boundary

Studies training-free video KV-cache compression through semantic smoothing
and progressive residual quantization. It is an important neighboring
quality/memory comparator, not evidence about two-frame convolution history.
Do not infer calibration details, packing costs, lightweight hardware logic
or exact rounding guarantees from the abstract. Reported GPU outcomes were
not reproduced.
