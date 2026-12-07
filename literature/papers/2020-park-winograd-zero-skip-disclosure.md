# Winograd transform convolution operations for neural networks

- Citation key: `park2020winogradzeroskip`.
- Inventor: Jun-Seok Park; original assignee: Samsung Electronics.
- Publication: US20200234124A1,2020-07-23.
- Source: [primary technical disclosure](https://patents.google.com/patent/US20200234124A1/en).
- Reviewed: 2026-12-07. Focused primary full-text reading, Figures8/13/14; not reproduced.

## Mechanism and comparison boundary

The controller measures zero density in transformed activations or weights.
It can select sequential channel skipping or parallel dot-product reduction.
The disclosure explains that repeated accumulator writes can outweigh avoided
multiplications when zeros are scarce. This is hardware precedent for a
cost-dependent sparse/dense Winograd choice, not merely weight pruning.

It does not establish a current-range precision policy or measured benefit on
this project's workloads. Register, metadata and transform costs still need
matched implementation comparisons. Treat the document as technical prior
work, without inferring a reproduced implementation or legal scope.
