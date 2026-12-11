# ApproxQA: A Unified Quality Assurance Framework for Approximate Computing

- Citation key: `wang2017approxqa`.
- Authors: Ting Wang; Qian Zhang; Qiang Xu.
- Publication: Design, Automation and Test in Europe (DATE), 2017, 254–257.
- Source: [primary PDF](https://www.cs.ucr.edu/~qzhang/approxqa.pdf).
- Reviewed: 2026-12-11. **Focused primary reading**: introduction and Sections III.A–C; Section IV.A for evaluation scope. Results not reproduced.

## Mechanism and comparison boundary

Combines a coarse Q-learning approximation-mode controller, a fine rollback
controller and a quality checker. Switching costs and recovery costs matter.
A fitted joint distribution of actual/checker errors determines a recovery
threshold; exact recovery removes the corresponding error events in the model.
Experiments use simulated CPU/NPU execution and modeled energy.

Joint online mode tuning and recovery are direct prior. Statistical assurance
depends on the checker/error distribution; it is not automatically an
anytime-valid guarantee under arbitrary input drift. A new audit design must
price reference computation, retained state, transitions and correction, rather
than crediting recovery as free. A sampled numerical-error ledger is distinct
from both this fitted controller and a per-input deterministic certificate.
