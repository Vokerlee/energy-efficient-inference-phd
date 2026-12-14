# Output Observability of Systems Over Finite Alphabets with Linear Internal Dynamics

- Citation key: `fan2016outputobservability`.
- Authors: Donglei Fan; Danielle C. Tarraf. arXiv:1607.03193v1, 2016.
- [Primary manuscript](https://arxiv.org/html/1607.03193v1).
- Focused reading, 14 December 2026: Sections 2–3, Section 4.1 theorem
  statements and Section 4.2 Definition 4. Full proof dependencies, later
  impossibility constructions and examples were not audited or reproduced.

## Prior apparatus and transfer limits

The authors distinguish recovering a state from predicting its quantized
outputs. Their observability hierarchy and finite-input observer construction
are substantive prior art for decision-relevant numerical state reduction.

The principal plant has real linear internal dynamics and quantized outputs.
The observer receives past inputs and outputs. A controller rounded at every
internal update, or a method that avoids acquiring reference outputs, requires
separate premises. Theorem 2 uses separation of forced responses from output
discontinuities; contraction alone is insufficient. Neither a generic new
observability principle nor free observation follows from an application to
precision control.
