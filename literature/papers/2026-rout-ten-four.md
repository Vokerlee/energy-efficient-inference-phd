# Ten-Four: An Open-Source Fused Dot Product Unit for Mixed-Precision GPGPU Tensor Cores

- Citation key: `rout2026tenfour`.
- Authors: Nikhil Rout; Blaise Tine.
- Version: arXiv:2512.00053v4, 2026-11-09.
- Source: [primary text](https://arxiv.org/html/2512.00053v4).
- Reviewed: 2026-12-09; **full-text focused reading**, §§3.2–3.6, 4.3–4.4.

## Mechanism and limits

Shared floating/integer accumulation, early addend alignment, per-lane MX scale
compensation and zero-driven lane gating are existing hardware mechanisms.
Runtime format selection does not itself choose precision from activation statistics.

Section4.4 reports finite bitwise comparisons; §3.2.4 specifies RNE whereas
Table3 lists commercial truncation. These statements require boundary-specific
comparison, rather than assuming universal arithmetic equivalence. Artifact RTL
was not inspected or executed. SAIF power estimates and sparse-mask overhead
are distinct from measurements of our chip; lower precision is not automatically
lower total power at every sparsity level.
