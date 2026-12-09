# Runtime Observability for Heterogeneous Attention Memory

- Citation key: `wei2026witprobe`.
- Authors: Fanzhe Wei; Li Liu; Ziyang Wang; Chenyu Wang.
- Version: arXiv2608.05863v1,6August2026; preprint.
- Source: [primary text](https://arxiv.org/html/2608.05863v1).
- Reviewed: 2026-12-09. Focused primary reading of Sections1–2 and contract definitions; complete theorem/artifact audit and architecture-specific probes not executed. Artifact README inspected at commit4da72d5e09b20e585b11412c9d7a24798e652f2a.

## Mechanism and comparison boundary

Defines update, select and read stages for dense, latent, sparse-selector
and recurrent attention memory. Local contracts carry an error metric and
strength label. Composition requires compatible metrics or justified bridges;
empirical stages cannot silently produce a certified chain.

The paper identifies reference-only residuals as invalid runtime witnesses and
distinguishes locally available observations from offline diagnostic values.
This establishes typed runtime composition and evidence-strength accounting;
merely adding such labels or a local-to-output diagram is not a new method.

The inspected contract sections do not instantiate an exp-free probability-code
producer with signed code-error moments or a fixed-array cost model. That is a
limited mechanism comparison, not proof of their absence throughout the work.
The architecture-specific probe injection is excluded from the artifact release.
Lean declarations, reported serving evidence and overhead were not reproduced.
