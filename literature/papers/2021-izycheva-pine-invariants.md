# Counterexample- and Simulation-Guided Floating-Point Loop Invariant Synthesis

- Citation key: `izycheva2021pine`.
- Authors: Anastasiia Izycheva; Eva Darulova; Helmut Seidl.
- Publication: SAS 2020 proceedings, online 2021, pages 156–177; DOI [10.1007/978-3-030-65474-0_8](https://doi.org/10.1007/978-3-030-65474-0_8).
- Primary: [author PDF](https://www.cs.cit.tum.de/fileadmin/w00cfj/pl/Papers/invariantSAS20.pdf), [publisher](https://link.springer.com/chapter/10.1007/978-3-030-65474-0_8).
- Reviewed: 2026-12-12. Focused Sections 2–4.7 and Figure 3; evaluation and underlying analyzer proofs not audited; no reproduction.

## Mechanism

Pine fits candidate polynomial invariants to simulated states, checks
inductiveness with real-valued SMT, and refines from counterexamples.
Additional, symmetric and nearby counterexamples reduce directional search
bias. Floating-point verification adds sound range-dependent roundoff
allowances; if needed, synthesis restarts with those allowances included.
Heuristic synthesis is not a completeness guarantee.

## Relevance and limits

Simulation-guided discovery plus formal finite-arithmetic validation is
established methodology. Candidate-specific range bounds can strengthen a
checker without assuming measured traces exhaust its domain.

The inspected construction targets non-nested numerical loops and compact
convex invariants. It does not synthesize a low-cost activation observer,
select neural precision online, or price array/memory/fallback work.
Adapting that methodology to a hardware controller needs its own problem,
supported arithmetic domain and demonstrated benefit; application alone
does not establish novelty. Compare [CEG4N](2024-matos-ceg4n.md) for static
neural quantization search and equivalence checking.
