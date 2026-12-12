# SimFlex: Statistical Sampling of Computer System Simulation

- Citation key: `wenisch2006simflex`.
- Authors: Thomas F. Wenisch; Roland E. Wunderlich; Michael Ferdman;
  Anastassia Ailamaki; Babak Falsafi; James C. Hoe.
- Publication: *IEEE Micro* 26(4), 18–31, 2006.
- DOI: [10.1109/MM.2006.79](https://doi.org/10.1109/MM.2006.79).
- Source: [author-hosted manuscript](https://compas.cs.stonybrook.edu/~mferdman/downloads.php/IEEE_MICRO06_SIMFLEX_Statistical_Sampling_of_Computer_System_Simulation.pdf).
- Reading: opening sampling/warming discussion and the “Online results”
  and “Matched-pair sample comparison” paragraphs with Figures 7–8,
  reviewed 12 December 2026. Checkpoint implementation, later path-correlation
  experiments and published speedups were not reproduced.

## Mechanism and significance

SimFlex uses warmed checkpoints to support sampled detailed simulation.
Its matched-pair method measures the same sampling units under two designs
and constructs confidence intervals directly for the observed performance
deltas. Lower variability of paired differences can reduce the required
sample relative to estimating absolute performance separately.

The warming discussion explicitly separates measurement bias from statistical
confidence. The online-results discussion randomizes checkpoint processing
to obtain successive representative subsets; it is not, by itself, a proof
of arbitrary optional-stopping coverage for every adaptive experiment.

## Use and boundary

“Preserve the comparison rather than separately estimating both results”
is already a concrete architecture-simulation technique. It is an essential
baseline for claim-directed fidelity, alongside relational verification and
multifidelity identification.

A common checkpoint does not automatically make arithmetic-substitution
errors equal after the two candidate executions diverge. Pairing helps
sampling variability; a claim about model bias needs additional evidence
or a valid comparative bound. New experiments should compare identical
workloads, reference contracts and measured costs rather than weaken this
baseline to independent marginal intervals.
