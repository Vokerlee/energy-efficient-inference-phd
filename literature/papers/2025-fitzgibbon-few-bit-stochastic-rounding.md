# On Stochastic Rounding with Few Random Bits

- Citation key: `fitzgibbon2025fewbits`.
- Authors: Andrew Fitzgibbon; Stephen Felix.
- Publication: IEEE ARITH 2025, pages 133–140; DOI 10.1109/ARITH64983.2025.00029.
- Source: [conference PDF](https://www.arith2025.org/proceedings/215900a133.pdf).
- Reviewed: 2026-12-03. **Focused full-text reading**, Sections I–IV, especially III.B–F and equation 8. Experiments not reproduced.
- Refreshed: 2026-12-11, [arXiv v1](https://arxiv.org/html/2504.20634v1), Sections III.B–F and equation 8; conditional probability interpretation below, no reproduction.

## Mechanism and relevance

Compares finite-randomness stochastic-rounding implementations and their bias.
Rounding the input to an intermediate precision before stochastic rounding
mitigates distribution-averaged bias; software QAT experiments illustrate why
implementation details matter. Hardware area/power are explicitly outside scope.

## Transfer boundary

Averaging bias over input values is different from conditional centering for
one fixed activation tensor. The proposed correction does not automatically
justify an independent-noise confidence bound for runtime inference. Reducing
probability resolution changes the quantizer; removing random bits that cannot
affect an existing comparison is a separate, potentially exact transformation.
Neither operation proves a physical RNG saving without its scheduling costs.

## Explicit comparator for a finite activation quantizer

For a fixed uniform target step, equation 8 rounds the fractional position to
the available probability grid before stochastic selection. Thus nearest-even
probability counts are an existing SRC-style comparator, not a new remedy.
Their deterministic probability-rounding error still gives nonzero conditional
bias at a fixed input. A smaller worst-case bias allowance alone does not
order total output MSE: changing the probability also changes variance.
Include exact endpoints, native arithmetic and ordinary deterministic nearest
rounding when comparing the finite-law policies; retain old results under
their original probability law.
