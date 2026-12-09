# Unbiased Markov Chain Monte Carlo Methods with Couplings

- Citation key: `jacob2020couplings`.
- Authors: Pierre E. Jacob; John O'Leary; Yves F. Atchadé.
- Version: Journal of the Royal Statistical Society: Series B, 82(3):543–600, 2020; DOI 10.1111/rssb.12336.
- Source: [journal-version PDF](https://utstat.toronto.edu/craiu/Papers/cm_disc.pdf).
- Reviewed: 2026-12-09. **Focused full-text reading**: Section 4.1 and Algorithm 2; MCMC experiments not reviewed or reproduced.

## Mechanism and boundary

Reviews maximal couplings with prescribed marginal distributions. Maximum
agreement is their shared probability mass, equivalently one minus total
variation. Algorithm 2 uses rejection sampling; its mean draw/evaluation cost
does not bound latency tails. Section 4.1 also points to deterministic
finite-support constructions.

This supplies a principled comparator for whole-vector quantization agreement.
Coordinatewise shared randomness need not attain vector-level maximal
agreement. Conversely, a mathematically maximal coupling does not establish a
bounded inexpensive hardware sampler, useful reuse rate or neural quality.
Finite vector support can grow exponentially with dimension. The inspected
paper does not propose activation-code reuse; translating its probability
identity to that setting is an application of established theory.
