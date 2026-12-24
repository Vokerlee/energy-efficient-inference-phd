# On the Complexity of Spill Everywhere under SSA Form

- Citation key: `bouchez2007spill`.
- Florent Bouchez, Alain Darte and Fabrice Rastello. [Full text](https://arxiv.org/pdf/0710.3642#page=4) (2007).
- Reading scope: the interval model without holes and Theorems 1–2. No transfer of the general SSA complexity results is assumed.

## What carries over

In the interval model, selecting weighted live ranges to keep under a register limit admits an integral solution via the consecutive incidence structure. This precedes the rounding argument used in the [retention derivation](../../notes/core/graph-release-and-the-price-of-retention.tex). Our execution order determines the intervals, and each pending position has both raw and accumulated forms. The charging step must still cover schedules that move only parts of a position.
