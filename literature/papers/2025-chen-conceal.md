# ConCeal: A Winograd convolution code template for optimising GCU in parallel

- Citation key: `chen2025conceal`.
- Authors: Tian Chen; Yu-an Tan; Thar Baker; Haokai Wu; Qiuyu Zhang; Yuanzhang Li.
- Publication: Journal of Parallel and Distributed Computing 203, 105108; online 21 May / September 2025 issue.
- Source: [ConCeal: A Winograd convolution code template for optimising GCU in parallel](https://research.brighton.ac.uk/en/publications/conceal-a-winograd-convolution-code-template-for-optimising-gcu-i/). [Publisher abstract](https://www.sciencedirect.com/science/article/pii/S0743731525000759); [DOI](https://doi.org/10.1016/j.jpdc.2025.105108).
- Reviewed: 2026-12-05. Reading status: **Publisher and primary institutional abstracts/metadata only. Author manuscript is embargoed until May 2027; full code/template details unread.**

## Mechanism and comparison boundary

The inspected abstract describes a GCU Winograd template combining task partitioning, memory layout and parallel execution, evaluated against optimized GEMM convolution. It is an implementation comparator for a portable engine and software/hardware mapping, rather than evidence for a new runtime quantizer. Reported software speedups do not determine energy or timing on a different matrix interface. Compare against strong implicit/GEMM paths and include surrounding transforms; obtain actual scheduling and precision details before attributing a unique feature or absence to this work.
