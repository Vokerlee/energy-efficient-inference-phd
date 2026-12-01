# WinoGen: A Highly Configurable Winograd Convolution IP Generator for Efficient CNN Acceleration on FPGA

- Citation key: `li2024winogen`.
- Authors: Mingjun Li; Pengjia Li; Shuo Yin; Shixin Chen; Beichen Li; Chong Tong; Jianlei Yang; Tinghuan Chen; Bei Yu.
- Publication: DAC 2024. DOI: 10.1145/3649329.3657392.
- Source: [author-hosted paper](https://www.cse.cuhk.edu.hk/~byu/papers/C221-DAC2024-WinoGen.pdf).
- Reviewed: 2026-12-01. Status: **full-text focused reading**.
- Focus: Sections 2, 4 and 5; Chisel generator not executed.

## Mechanism and relevance

Generates configurable Winograd hardware with structured transforms,
add/subtract/shift logic, explicit transformation buffers, multiplication
and accumulation modules. Controllers adapt supported kernel/tile sizes
within the generated architecture. Resource and latency models guide
configuration; reported evaluations use FPGA implementation.

## Comparison boundary

Runtime kernel/tile configurability and pipelined transforms are established
hardware capabilities. They do not alone establish live source-range-driven
precision or path selection. This reading does not identify a causal-video
integer representability guard, but is not an exhaustive novelty search.
Its FPGA organization is a cost/dataflow comparator; reported efficiency
cannot be transferred to a K256/N128 systolic interface. Compare transform
buffers and controller costs alongside arithmetic savings.
