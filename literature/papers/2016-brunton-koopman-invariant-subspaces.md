# Koopman Invariant Subspaces and Finite Linear Representations of Nonlinear Dynamical Systems for Control

- Citation key: `brunton2016koopman`.
- Authors: Steven L. Brunton; Bingni W. Brunton; Joshua L. Proctor; J. Nathan Kutz.
- Publication: PLOS ONE 11(2), e0150171, 2016; DOI 10.1371/journal.pone.0150171.
- Inspected source: [2015 preprint, version 2](https://arxiv.org/html/1510.03007v2); publication metadata checked against the publisher.
- Reviewed: 2026-12-12. Focused Section 2 composition-operator definition and Section 3 invariant-observable formulation, equations 4–10; state-inclusion impossibility arguments, identification procedures and control experiments not audited.

## Established apparatus and comparison boundary

The Koopman operator advances observables by composition with the state
transition. An invariant finite-dimensional space of observables admits an
exact linear update on their values. Closure of retained statistics under
known transformations is therefore an established mathematical idea.

A quadratic-observable description of tensor transformations is a
specialization of this apparatus, rather than a new generic lifting principle.
Choosing a small invariant space does not alone bound the cost of acquiring
its observables, updating them, or representing them in finite words. Those
obligations need explicit numerical and architectural models. The inspected
formulation does not supply a runtime quantization controller or establish
energy savings for one.
