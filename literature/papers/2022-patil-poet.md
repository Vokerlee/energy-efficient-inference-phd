# POET: Training Neural Networks on Tiny Devices with Integrated Rematerialization and Paging

- Citation key: `patil2022poet`.
- Shishir G. Patil, Paras Jain, Prabal Dutta, Ion Stoica and Joseph Gonzalez. ICML 2022.
- [Proceedings](https://proceedings.mlr.press/v162/patil22b.html) · [Full text](https://proceedings.mlr.press/v162/patil22b/patil22b.pdf#page=6).
- Reading scope limited to the optimizer overview, paging variables, runtime constraints and the transfer planner in Section 5.5. No measurements reproduced.

## What carries over

Joint recomputation and paging under a runtime limit are established. The transfer planner accounts for memory bus contention. Any comparison should allow an ordinary scheduler to move a transfer earlier. Our [one-event program](../../notes/core/one-global-dependency-and-many-local-graphs.tex) restricts the graph and asks when aggregate loads admit constructive schedules independent of the number of repeated positions. It does not claim general dominance over POET.
