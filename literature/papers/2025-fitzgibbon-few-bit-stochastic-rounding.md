# On Stochastic Rounding with Few Random Bits

- Citation key: `fitzgibbon2025fewbits`.
- Authors: Andrew Fitzgibbon; Stephen Felix.
- Publication: IEEE ARITH 2025, pages 133–140; DOI 10.1109/ARITH64983.2025.00029.
- Source: [conference PDF](https://www.arith2025.org/proceedings/215900a133.pdf).
- Reviewed: 2026-12-03. **Focused full-text reading**, Sections I–IV, especially III.B–F and equation 8. Experiments not reproduced.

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
