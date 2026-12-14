# Network Calculus: A Theory of Deterministic Queuing Systems for the Internet

- Citation key: `leboudec2001netcal`.
- Authors: Jean-Yves Le Boudec; Patrick Thiran.
- Springer, Lecture Notes in Computer Science 2050, 2001.
- [Author book page](https://leboudec.github.io/netcal/) and
  [primary online PDF](https://leboudec.github.io/netcal/latex/netCalBook.pdf).
- Reviewed 13 December 2026: online version dated 23 August 2022,
  Section 1.7.2 Definitions 1.7.1–4, equation 1.21 and Theorem 1.7.1 statement.
  Later proof dependencies, broader algebraic theory and examples not audited.

## Existing abstraction and boundary

A packetizer rounds cumulative fluid progress down to a completed-packet boundary.
Its residual is bounded by the maximum packet length. The declared cumulative
packet sequence is unbounded, with finite maximum increment. The section also
states effects on lossless FIFO delay, backlog and service guarantees.

This is a strong baseline for comparing logical-coordinate and native-vector
accounting. A residual bound for one declared packetization does not directly
bound two adaptive segmentations with different future starts, eligibility or
prices. State the actual transfer problem and charge buffering, alignment and
conversion. Feeder-byte counts alone do not measure accelerator cycles or energy.

## Observer-service revisit, 14 December 2026

Additionally inspected Definition 1.3.2, Proposition 1.3.6 and the backlog/delay
statements in Theorems 1.4.1–1.4.2 of the same dated online version. Their proof
dependencies and full applicability conditions were not independently audited;
the extracted proof text has inconsistent signs, so it is not used as a proof
transcription.

Arrival/service envelopes already separate total work, burstiness, retained
backlog and delay. A low average observer cost is insufficient for a per-input
deadline. Construct a valid workload/service model, including dependencies and
memory ports, before applying these bounds; counting remaining operations does
not directly give buffered tensor bytes or guarantee parallel execution.
