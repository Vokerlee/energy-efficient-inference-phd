# Differentiate Everything with a Reversible Embeded Domain-Specific Language

- Citation key: `liu2021nilang`.
- Jin-Guo Liu, Taine Zhao. arXiv:2003.04617, v3, 31 January 2021.
  First submitted in 2020; conference acceptance not established here.
- [Primary text](https://arxiv.org/html/2003.04617),
  [version metadata](https://arxiv.org/abs/2003.04617).
- Focused reading, 15 December 2026: Section 2; selected Sections 3.1–3.3
  instruction, memory and control rules; Appendix F round-off discussion.
  Compiler, full semantics and benchmark implementations unaudited.

## Existing apparatus and transfer boundary

NiLang provides reverse execution and explicit memory/control rules.
Its numerical discussion qualifies floating-point reversibility rather than
guaranteeing exact recovery for arbitrary floating-point programs.

Reverse execution and compute/copy/uncompute are established tools. A native
matrix recovery proposal still needs actual rounding, information-loss and
cost arguments. Generated inverse syntax alone proves neither bitwise
reconstruction nor accelerator efficiency. No software was executed.
