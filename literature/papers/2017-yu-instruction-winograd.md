# Instruction Driven Cross-Layer CNN Accelerator with Winograd Transformation on FPGA

- Citation key: `yu2017instructionwinograd`.
- Authors: Jincheng Yu; Yiming Hu; Xuefei Ning; Jiantao Qiu; Kaiyuan Guo; Yu Wang; Huazhong Yang.
- Publication: FPT 2017.
- Sources: [author PDF](https://nicsefc.ee.tsinghua.edu.cn/nics_file/pdf/publications/2017/FPT17_234.pdf), [publisher record](https://ieeexplore.ieee.org/document/8280147).
- Reviewed: 2026-11-30. Status: **primary PDF, abstract and opening of Section III**; remaining implementation details not reviewed.

## Findings and relevance

Describes instruction-driven Winograd execution, cross-layer scheduling and an
adapted on-chip memory organization. Programmability and reducing intermediate
transfers were already explicit hardware objectives; an ISA mode or fusion
descriptor alone is insufficient as a new contribution.

## Limits

The VGG-D FPGA case is not evidence for live activation-range selection,
generative-model fidelity or a different accelerator's energy. Reported savings
have not been reproduced. The limited reading does not establish whether its
complete instruction set contains a particular automatic path-selection policy.
