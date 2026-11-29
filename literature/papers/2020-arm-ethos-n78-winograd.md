# Arm Ethos-N78: commercial NPU support for Winograd convolution

- Citation key: `arm2020ethosn78`.
- Author: Arm Ltd.
- Publication: Ethos-N78 product brief, May 2020; companion Arm NN 24.08 runtime documentation.
- Sources: [official product brief](https://developer.arm.com/-/media/Arm%20Developer%20Community/PDF/AI-ML%20Datasheet%20and%20briefs/Arm%20Ethos-N78%20Product%20Brief-%20May%202020.pdf?hash=C41FE09C12F95BE93AA84F45741C3B5791BB37CE&revision=3018a430-b710-4efd-a69b-350e3ce9dd8f), [Arm NN 24.08 backend options](https://arm-software.github.io/armnn/24.08/runtimeoptions.html).
- Reviewed: **2026-11-30**. Status: **focused primary documentation reading**; product-brief specification table and EthosNAcc options. No device execution or RTL inspection.

## Evidence and relevance

The commercial NPU IP brief explicitly lists Winograd hardware support and
INT8/INT16 formats. Its stated 2.25x peak gain is a vendor specification, not
an independently measured whole-network speedup. Arm NN documents an
EthosNAcc option to disable Winograd, confirming a selectable execution path.

This is a concrete hardware comparator to complement NVDLA's published
pre-addition and post-addition datapaths. GPU library support restrictions
cannot establish which convolution method is best in a custom NPU.

## Limits

The brief does not disclose transform pipeline latency, banking, arithmetic
order or decision criteria. A software selection option does not establish
per-tile autonomous adaptation. Neither source proves current worldwide
state-of-the-art performance or specifies a BF16/FP8 systolic implementation.
