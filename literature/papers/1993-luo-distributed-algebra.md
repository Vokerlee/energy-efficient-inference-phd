# On the Communication Complexity of Distributed Algebraic Computation

- Citation key: `luo1993distributed`.
- Authors: Zhi-Quan Luo and John N. Tsitsiklis.
- [Source](https://www.mit.edu/~jnt/Papers/J047-93-luo-algebr.pdf). Focused reading on 2026-12-26, JACM 40(5), 1993, protocol definitions, Section 3.1, Theorems 3.1–3.2 and Section 5, Theorem 5.1.

## Role in the communication comparison

For one-way computation, Theorem 3.1 and equation (3.3) recall
Abelson's gradient-span bound. Varying the query at a fixed sender
input can expose more directions than a single query. In finite
dimension a finite selection spans those directions. A stack
of query derivatives is therefore an established local test.
Theorem 3.2 treats several polynomial outputs using derivatives
in the other input. The protocols count exact smooth real messages.

The two-way mixed derivative bound is stated for smooth real communication. The authors also pursue stronger lower bounds in the algebraic model. Neither the number of real messages nor the rank of one local derivative by itself counts bits at fixed accuracy.
