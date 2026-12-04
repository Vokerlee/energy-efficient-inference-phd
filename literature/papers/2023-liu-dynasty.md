# DYNASTY: Block-Wise Dynamic-Precision Neural Network Training Acceleration via Online Quantization Sensitivity Analytics

- Citation key: `liu2023dynasty`.
- Authors: Ruoyang Liu; Chenhan Wei; Yixiong Yang; Wenxun Wang; Huazhong Yang; Yongpan Liu.
- Publication: ASP-DAC2023; reviewed arXiv2210.17047v1 (2022), which retains placeholder DOI metadata.
- Source: [primary paper](https://arxiv.org/pdf/2210.17047).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, §§3.1–3.3,4; Figure2.

## Mechanism and comparison boundary

Hardware-supported training assigns block-floating precision to4×4 blocks.
Range and gradient statistics feed sensitivity analytics after minibatches;
precision maps update after epochs. A relaxed optimization, global average-width
control and temporal smoothing replace expensive discrete search.

This establishes hardware online sensitivity, precision allocation and smoothing
as prior art. Epoch maps using training gradients differ from selecting each
current inference vector under a deterministic source-error budget. Neither
that distinction nor a cheaper implementation alone establishes novelty.
Its hardware includes square-sum units, logarithm lookup and map state; charge
these control costs when transferring its design. Training accuracy and
bit-serial speedups do not establish fixed-width inference-array gains.
