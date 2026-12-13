# Softermax: Hardware/Software Co-Design of an Efficient Softmax for Transformers

- Citation key: `stevens2021softermax`.
- Authors: Jacob R. Stevens, Rangharajan Venkatesan, Steve Dai, Brucek Khailany and Anand Raghunathan.
- Publication: DAC2021,469–474; DOI10.1109/DAC18074.2021.9586134.
- Source: [primary preprint](https://arxiv.org/html/2103.09301v1); [NVIDIA record](https://research.nvidia.com/publication/2021-12_softermax-hardwaresoftware-co-design-efficient-softmax-transformers).
- Reviewed13December2026: SectionsIII.A–C, IV.A–C and TableI/software setup. RTL, implementation results and fine-tuning were not reproduced.

## Existing mechanism and comparison boundary

Already combines base-two exponentials, low-precision operations and online
normalization. Integer ceiling maxima make renormalization factors integral
powers of two, implemented with shifts. Its hardware separates unnormalized
computation from final normalization. TableI specifies Q(1,15) unnormalized
values despite8-bit inputs/outputs; the entire internal state is not8-bit.
Reported accuracy uses Softermax-aware fine-tuning.

Dyadic online normalization is therefore established hardware practice. A
future-rescaling carrier must preserve a declared quantizer and account for
state, final division and decoding. Preserving deferred requantization does
not automatically reproduce a previously accumulated online PV result or this
paper's fixed-point arithmetic. Neither area/energy figures nor model accuracy
transfer to another datapath or an unchanged FP32 result port.
