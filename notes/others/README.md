# Specialized references

[Core](../README.md#core) · [Supporting notes](../supporting/README.md)

Use this catalogue when you need a specific assumption, counterexample,
algorithm or workload. Start with the question closest to your own.
The last column counts the notes in that topic.

| Topic | Question | Notes |
|---|---|---:|
| [Decision memory in tensor graphs](foundations/README.md) | What information must survive the loss of an input? | 18 |
| [Representation and arithmetic](arithmetic/README.md) | What can the operand format represent exactly? | 32 |
| [Rounding and error propagation](rounding/README.md) | Which error components can reinforce or cancel? | 43 |
| [Convolution and matrix algorithms](convolution/README.md) | How does the lowering affect what must be carried through the matrix operation? | 13 |
| [Observations and encodings](observation/README.md) | What can a controller know before it commits to an operation? | 29 |
| [Decisions and continuation](decisions/README.md) | Which later decisions can still be implemented? | 19 |
| [Precision and numerical feasibility](precision/README.md) | When does one numerical choice dominate another? | 29 |
| [Scheduling and service](scheduling/README.md) | When does a feasible operation fit the schedule? | 17 |
| [Retention and capacity](retention/README.md) | What occupies the storage while a decision is pending? | 31 |
| [Attention, normalization and nonlinear operations](receivers/README.md) | Which features of the downstream operation determine a safe error bound? | 22 |
| [Evaluation and workload selection](methodology/README.md) | How much of the workload can this change affect, and which baseline should it beat? | 2 |
