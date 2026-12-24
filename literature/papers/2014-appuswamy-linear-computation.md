# Computing Linear Functions by Linear Coding Over Networks

- Citation key `appuswamy2014linear`.
- Rathinakumar Appuswamy and Massimo Franceschetti. IEEE Transactions on Information Theory 60(1), 2014. [Author PDF](https://web.eng.ucsd.edu/~massimo/Papers_files/LinearCoding.pdf).
- Reading scope. Problem model, Section II including Theorem II.4, and scope of the cut comparison in Section III.

## Relevance

Represent each write by a node and its readers by a broadcast of that word. With fixed readers a linear implementation is a restricted instance of computing a linear function in a network. The paper gives an algebraic solvability criterion for linear codes and distinguishes target classes for which a cut condition suffices from cases where it fails. A general claim that rank cuts can miss network restrictions would repeat known work.

## Boundary

The [one-write converse](../../notes/core/which-reads-can-save-a-discarded-matrix-result.tex) uses a fresh full-alphabet source at every write and fixed write addresses. These hypotheses make every update locally bijective in its source. That allows a comparison with nonlinear update functions and data-dependent reads on individual executions. An arbitrary network node need not have this property. The paper is a baseline for the fixed linear realization, not evidence for the stronger converse.
