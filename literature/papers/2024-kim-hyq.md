# HyQ: Hardware-Friendly Post-Training Quantization for CNN-Transformer Hybrid Networks

- Citation key: `kim2024hyq`.
- Authors: Nam Joon Kim; Jongho Lee; Hyun Kim.
- Publication: IJCAI2024, pp.4291–4299.
- [Proceedings](https://ijcai.org/proceedings/2024/474), [paper](https://ijcai.org/proceedings/2024/0474.pdf), [code](https://github.com/IDSL-SeoulTech/HyQ).
- DOI:10.24963/ijcai.2024/474.
- Reviewed:2026-12-05. **Full-text focused reading:** Sections3.1–3.3,4.1 and4.4; PDF text accessed, figures not visually inspected. Results/code not reproduced.

## Mechanism and boundary

QADS balances activation/weight channel ranges, optimizing quantized receiving
output error and absorbing activation scaling into quantizer parameters.
Section4.1 uses100 unlabeled calibration images and1000 optimizer iterations.
This is prepared model-specific optimization, not an autonomous live-input policy.

The separate LinMax path replaces the polynomial exponential approximation with
a linear integer expression. Section4.4 evaluates its RTL on a Zynq FPGA;
component resource/power results do not establish whole-network energy savings.

Useful precedents are receiving-error objectives and accounting for vector-unit
arithmetic alongside matrix products. Calibration, fixed factors and component
measurements delimit the comparison; they neither close a concrete calibration-free
hardware mechanism nor establish its novelty. No Winograd feeder is evaluated.
