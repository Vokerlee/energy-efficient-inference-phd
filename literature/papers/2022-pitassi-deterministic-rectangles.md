# Introduction to Communication Complexity

- Citation key `pitassi2022rectangles`.
- Toniann Pitassi, Communication Complexity and Applications, lecture 2, Spring 2022. [University lecture notes](https://www.cs.toronto.ca/~toni/Courses/CommComplexity2022/Lectures/deterministic-cc.pdf).
- Reading scope. Deterministic protocols and rectangles in Section 1, and the fooling-set lower bound in Lemma 6. This is a technical exposition of existing methods.

## Role in the argument

A deterministic message transcript restricts the two inputs to a rectangle. A set of input pairs that cannot share leaves gives a lower bound. If only one party needs the answer, outputs may differ at the same leaf for different inputs of that party. A valid crossing argument must hold its input fixed.

## Boundary

The [return-path comparison](../../notes/core/when-an-accelerator-should-ask-before-returning-a-result.tex) uses this one-sided form for simultaneous scalar thresholds. It also accounts separately for the widths of forward and reverse packets and constructs a request code from a partition of the contexts. Standard rectangles and fooling sets are the starting tools.
