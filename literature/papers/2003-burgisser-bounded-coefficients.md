# Lower Bounds on the Bounded Coefficient Complexity of Bilinear Maps

- Citation key: `burgisser2003bounded`.
- Peter Bürgisser; Martin Lotz.
- arXiv:cs/0301016v1, 16 January 2003.
- [Primary preprint](https://arxiv.org/pdf/cs/0301016v1).
- Reviewed 14 December 2026: Introduction and Section 2.1, Definitions 2.2–2.3. Later lower-bound proofs and implementations not audited.

## Existing restricted algebraic complexity model

The circuit model computes over complex numbers and restricts scalar
multiplication constants to bounded magnitude. It already treats the cost of
linear preparation and bilinear computation within a shared formalism.

A small coefficient does not guarantee that intermediate sums remain exactly
representable in a finite word format. Conversely, its scalar instruction
count is not the number of fixed-width matrix issues or memory services.
Do not transfer convolution asymptotics directly to finite accelerator latency
or claim that adding coefficient restrictions creates a new general apparatus.
