# Comments on Cut-Set Bounds on Network Function Computation

- Citation key: `huang2017correction`.
- Cupjin Huang, Zihan Tan, Shenghao Yang and Xuan Guang.
- [Primary text](https://arxiv.org/pdf/1501.01084v3).
  Focused reading of the introduction and the cut example discussion on page 6, 26 December 2026.

## Scope of the correction

An input on the far side of a cut can still affect the cut
message in a general network. A count of all source functions
using one shared equivalence relation can then overstate the
required information. The authors distinguish this case from
[tree aggregation](2010-appuswamy-tree-computation.md).

When comparing accelerator schedules, specify which operands may
affect a message. Replacing a schedule by an undirected drawing
can silently remove an opportunity to ask a query first.
