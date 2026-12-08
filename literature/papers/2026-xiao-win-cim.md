# Win-CIM: A Winograd-optimized full-Digital Computing-in-Memory accelerator for general convolution in CNNs

- Citation key: `xiao2026wincim`.
- Authors: Han Xiao; Yuanzhen Liu; Ruiyong Zhao; Yulan Liu; Jing Chen.
- Publication: Microelectronics Journal 174, 107247; August 2026.
- Source: [Win-CIM: A Winograd-optimized full-Digital Computing-in-Memory accelerator for general convolution in CNNs](https://www.sciencedirect.com/science/article/abs/pii/S1879239126002031). [DOI](https://doi.org/10.1016/j.mejo.2026.107247); Crossref author/issue metadata verified.
- Reviewed: 2026-12-05. Reading status: **Publisher indexed abstract/highlights/introduction only; full algorithm/circuit/instruction sections unread.**

Refresh 2026-12-08: the primary publisher's indexed section excerpts additionally
expose the hardware-support and custom-instruction boundaries. These excerpts
are partial reading, not access to the full derivation, figures or measurements.

## Mechanism and comparison boundary

The inspected material describes a general-purpose Winograd lowering into dot products, digital computing-in-memory hardware and custom RISC-V instructions for model execution. Thus general convolution lowering plus ISA/hardware integration is established comparison territory. The abstract does not expose a live activation range/outlier policy, and does not prove that none exists. Reported multiplication efficiency is not complete-system energy, nor evidence for a systolic/photonic interface. Inspect GWino, conversions and instruction semantics before a narrower novelty claim.

## Processor and memory boundaries in the inspected excerpts

The hardware-support excerpt assigns preprocessing and reconstruction to the
processor. The accelerated block covers several Winograd configurations over
a4x4 input, including3x3 and2x2 filter cases. This is a more specific comparison
than an ordinary multiplication-count reduction: the transforms and final
reconstruction are outside that accelerated block.

The custom-instruction excerpt describes a CPU-controlled coprocessor and DMA
with a256-bit AXI interconnect. The CPU schedules convolutions and executes
other operations. Interconnect width alone does not establish sustained
delivery, buffering or a complete-model energy denominator. The abstract's
20.04TOPS/W figure is explicitly scoped to multiplication, so it must not be
used as a measured price for the omitted processor-side work or for an entire
inference pipeline.

For a joint precision/transform/memory comparison, keep processor transforms,
operand delivery, accelerated products, result reconstruction and control as
separate paid stages. A design placing transforms beside the matrix unit must
compare that placement with this processor-offload boundary. The excerpts do
not reveal a current-input range predictor, quantization calibration procedure,
or exact instruction fields; those remain unread rather than presumed absent.
