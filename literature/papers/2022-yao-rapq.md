# RAPQ: Rescuing Accuracy for Power-of-Two Low-bit Post-training Quantization

- Citation key: `yao2022rapq`.
- Authors: Hongyi Yao; Pu Li; Jian Cao; Xiangcheng Liu; Chenying Xie;
  Bingzhang Wang.
- IJCAI 2022, pages 1573–1579; DOI `10.24963/ijcai.2022/219`.
- [Publisher record](https://ijcai.org/proceedings/2022/219);
  [inspected author version](https://arxiv.org/html/2204.12322v1).
- Reviewed 13 December 2026: quantizer definition, Section 3.1 scale/rounding/
  clipping discussion, Section 4.1 calibration formulation and freeze sequence.
  Complete proof dependencies, experiments and implementation not reproduced.

## Mechanism and assumptions

Power-of-two scales trade rounding resolution against clipping. The method
optimizes scales and rounded weights during post-training calibration, then
freezes the scales and stores quantized weights. Activation scales are adjusted
through the described gradient approximation. “Dynamic” adjustment in this
preparation procedure is not a calibration-free hardware controller choosing
fresh scales from each runtime activation block.

## Boundary for regrouping research

Nearest, downward and upward scale rounding have different error contracts.
A proof requiring upward range-covering scales and no clipping cannot be
imported into a calibrated clipping quantizer merely because both use binary
scale exponents. The paper supports this required distinction; it does not
itself supply our physical packet-grouping or cumulative resource certificate.
