# DVD-Quant: Data-free Video Diffusion Transformers Quantization

- Citation key: `li2026dvdquant`.
- Authors: Zhiteng Li; Hanxuan Li; Junyi Wu; Kai Liu; Haotong Qin; Linghe Kong; Guihai Chen; Yulun Zhang; Xiaokang Yang.
- Source: [primary record](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3bd28dd5cc4e15f9e019da13cc0c4844-Abstract-Conference.html).
- Reviewed2026-12-07: [primary method, sections3.2–3.3](https://arxiv.org/html/2505.18663v3); evaluation scope inspected. No results reproduced.

## Mechanism, relevance and limits

ARQ combines a fast Hadamard transform with current activation-channel maxima and online scaling, without activation calibration data. Equation10 retains a diagonal scale between quantized activation and weight matrices; arbitrary K-channel scales cannot generally become one output scale. Its concrete implementation and cost need checking.

Delta-guided bit switching uses accumulated normalized L1 changes between successive model output features. Below a threshold it selects lower activation precision for a whole denoising step; crossing the threshold selects higher precision and resets the accumulator. The threshold is a hyperparameter, not a proof of task-error control.

Thus calibration-free, input-dependent generative precision adaptation is already prior art. A bounded current-row controller, source lifetime and paid sparse correction require a more specific comparison. Reported GPU speed is not matrix-array energy. At [repository commit430cde6](https://github.com/lhxcs/DVD-Quant/tree/430cde64b6c8b8e379ab8b9f6522c8c1d4cab752), the root contains only README, license, ignore file and assets; no executable implementation was inspected.
