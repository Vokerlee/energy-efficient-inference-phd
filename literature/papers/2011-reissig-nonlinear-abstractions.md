# Computing abstractions of nonlinear systems

- Citation key: `reissig2011nonlinearabstractions`.
- Author: Gunther Reißig.
- Publication: IEEE Transactions on Automatic Control 56(11), 2583–2598, 2011; DOI 10.1109/TAC.2011.2118950.
- Source: [accepted manuscript, arXiv v3](https://arxiv.org/pdf/0910.2187v3).
- Reviewed 14 December 2026: Introduction, Section II, Section III hypotheses H1/H2, Proposition III.5, Theorem III.7 and Figure 3 with local supporting discussion. Full convexity proofs, numerical example and implementation were not independently audited or reproduced.

## Existing apparatus and transfer boundary

Finite-memory abstractions retain consistency over finite time windows.
Polyhedral outer approximations of attainable sets yield conservative behavior
languages. Increasing memory can exclude spurious histories.

This is a prior for temporal refinement, not a minimum-state rounded-machine
certificate. In particular, H1 assumes smooth invertibility; a native rounding
map generally merges values and fails that premise. Convex attainable sets
also differ from convex classes of observationally equivalent scalar states.
The paper motivates precise comparisons between these contracts; it does not
justify transferring continuous-system guarantees directly to numerical guards
or hardware energy estimates.
