# Understanding and Mitigating Numerical Sources of Nondeterminism in LLM Inference

- Citation key: `yuan2025numericalnondeterminism`.
- Jiayi Yuan, Hao Li, Xinheng Ding, Wenya Xie, Yu-Jhe Li, Wentian Zhao,
  Kun Wan, Jing Shi, Xia Hu, Zirui Liu. NeurIPS 2025, volume 38.
- [Proceedings metadata](https://papers.nips.cc/paper_files/paper/2025/hash/f80094a824ba5912d4a2de169c404a40-Abstract-Conference.html),
  [primary text](https://papers.nips.cc/paper_files/paper/2025/file/f80094a824ba5912d4a2de169c404a40-Paper-Conference.pdf).
- Focused reading, 15 December 2026: abstract and introduction only.
  Kernels, experiments and later analyses not independently audited.

## Existing observation and transfer boundary

The paper reports sensitivity of LLM evaluation to numerical precision and
system configuration and proposes a more reproducible inference pipeline.

This is prior motivation for separating numerical implementation effects
from an algorithmic conclusion. The inspected material establishes no shared
tree constraint for our accelerator, universal stochastic law, compute-bound
energy gain or justification to change the research target to LLMs.
No reported result was reproduced.
