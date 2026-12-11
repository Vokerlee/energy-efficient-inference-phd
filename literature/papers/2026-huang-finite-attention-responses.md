# Exact Finite Attention Responses From RoPE Derivatives

- Citation key: `huang2026finiteattention`.
- Authors: Julie Huang; Maggie Chlon; Gregory Gutin; Leon Chlon.
- Version: arXiv:2609.14127v1, 12 September 2026; preprint.
- Sources: [record](https://arxiv.org/abs/2609.14127); [primary text](https://arxiv.org/html/2609.14127v1).
- Reviewed: 2026-12-11. Focused reading: Sections 2.2–3.2 and Appendix D.1–D.3, D.6; experiments and code not reproduced.

## Mechanism and comparison boundary

Derives exact local attention-output changes for prescribed score/value
increments, including their interaction and sparse-support evaluation.
The single-entry precision-repair specialization retains full softmax
renormalization. Greedy repair uses the original cache and target write.
Downstream predictions use a baseline gradient; exactness concerns the
local edited attention write.

Transporting a sparse score edit to an output-vector update is therefore
explicit prior, including precision repair. A runtime controller without
reference access still needs attainable observations, valid uncertainty
bounds, finite arithmetic and paid state/traffic. Those are research questions,
not evidence of novelty from a different model family. The local identities
do not establish whole-network error dominance or target-chip savings.
