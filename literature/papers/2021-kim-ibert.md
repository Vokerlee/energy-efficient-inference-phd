# I-BERT: Integer-only BERT Quantization

- Citation key: `kim2021ibert`.
- Authors: Sehoon Kim, Amir Gholami, Zhewei Yao, Michael W. Mahoney and Kurt Keutzer.
- Publication: ICML, PMLR 139, pp. 5506–5518, 2021.
- Source: [proceedings and paper](https://proceedings.mlr.press/v139/kim21d.html).
- Reviewed: 2026-12-21. **Focused primary-text reading**, Section 3.6 and Algorithm 4.

The LayerNorm route computes token-dependent moments and uses an
integer square-root procedure. This is a comparator for an integer
normalization implementation. It does not choose which incoming
dyadic group statistics to retain under a receiver accuracy and
bank-service constraint. Its fine-tuned language-model task results
and reported latency do not price that different device interface.
