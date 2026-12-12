# SMARTS: Accelerating Microarchitecture Simulation via Rigorous Statistical Sampling

- Citation key: `wunderlich2003smarts`.
- Authors: Roland E. Wunderlich; Thomas F. Wenisch; Babak Falsafi; James C. Hoe.
- Publication: ISCA 2003, pp. 84–95.
- Source: [author-hosted conference manuscript](https://users.ece.cmu.edu/~jhoe/distribution/2003/isca03.pdf).
- Reading: Sections 2 and 3.1, with Section 5.1 bias caveat, reviewed
  12 December 2026. Other parameter studies, proofs and experiments were
  not independently audited or reproduced.

## Mechanism and assumptions

SMARTS alternates detailed measurement of selected instruction windows
with functional fast-forwarding. It uses observed variability to configure
sampling precision. Functional and detailed warming address state that would
otherwise be stale at each measurement window.

The confidence calculations address sampling uncertainty. The text separately
identifies systematic measurement bias and requires an additional allowance
when bias is bounded. Its systematic-sampling discussion also depends on
the population's periodicity/correlation properties; the reported benchmark
observation is not a universal property of neural workloads.

## Use and boundary

Selective detailed simulation, warmed state and quantified mean-estimation
accuracy are established methods. A proposed adaptive simulator cannot claim
novelty from those ideas alone.

Arithmetic substitution can change numerical values and data-dependent
execution, creating a model discrepancy beyond sample selection. More samples
do not establish a bound on that discrepancy. Conversely, arithmetic-induced
bias must be compared with the paper's existing treatment of measurement bias,
not described as a wholly new uncertainty category. A claim-specific method
needs an actual way to obtain or avoid that allowance under stated costs.
