# High-Level Design of Precision-Scalable DNN Accelerators Based on Sum-Together Multipliers

- Citation key: `urbinati2024sumtogether`.
- Authors: Luca Urbinati; Mario R. Casu.
- Source: [primary text](https://iris.polito.it/retrieve/handle/11583/2987476/32329176-42b6-4aff-b1eb-a5e9c781f232/High-Level_Design_of_Precision-Scalable_DNN_Accelerators_Based_on_Sum-Together_Multipliers.pdf).
- Reading: Primary sectionsIII-A1/III-A2 and design-flow/SoC scope; reviewed2026-12-07; unreproduced.

## Mechanism and comparison boundary

ST multipliers combine low-precision products internally. The work maps prepared mixed-precision MLPerf Tiny models onto HLS convolution/depthwise/FC accelerators and implements uniform integer quantization. SectionIII-A2 folds activation-zero-point weight-sum corrections offline under fixed-parameter assumptions. With a changing current-row zero point, only the weight sum remains offline; its row-dependent correction stays live.

This is a concrete affine-quantization and hardware-cost comparator. Implemented quantizer arithmetic differs from online parameter/precision selection. It does not establish our current-row controller, and its SoC latency/energy ranking cannot transfer to fixed-width array/data-path costs. No implementation or PPA result was reproduced.
