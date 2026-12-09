# Quant-PIM: An Energy-efficient Processing-in-memory Accelerator for Layer-wise Quantized Neural Networks

- Citation key: `lee2021quantpim`.
- Authors: Young Seo Lee; Eui-Young Chung; Young-Ho Gong; Sung Woo Chung.
- Publication: IEEE Embedded Systems Letters 13(4), 162–165 (2021).
- Sources: [author-hosted manuscript](https://dtl.yonsei.ac.kr/docs/International_Journal/%5B2021%5D%5BIEEE_ESL%5D%5BQuant-PIMAn%20Energy-efficient%20Processing-in-memory%20Accelerator%20for%20Layer-wise%20Quantized%20Neural%20Networks%5D.pdf); [DOI](https://doi.org/10.1109/LES.2021.3050253).
- Reading: primary manuscript §§III–IV, 2026-12-09; results not reproduced.

## Mechanism and relevance

Changes HBM column I/O gating to transfer selected bits, with binary MAC units
on the logic die. At precision at most eight bits, two blocks share a memory
operation. The host supplies the required layer precision with the command.
Thus narrow computation alone does not establish narrower physical accesses;
the memory interface is an explicit part of the design.

## Scope and evidence

Evaluation chooses layer precisions by removing low bits until accuracy changes.
It combines synthesized logic with memory and system simulation; it is not a
measured complete chip. This establishes precision-dependent memory gating as
prior work. It does not establish an online current-activation range controller
or exact future-scale query refinement. Those are different questions whose
usefulness and novelty need separate evidence.
