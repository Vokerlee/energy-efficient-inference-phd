# Exploiting data encoding and reordering for low-power streaming in systolic arrays

- Citation key: `peltekis2023reordering`.
- Authors: Christodoulos Peltekis; Dionysios Filippas; Giorgos Dimitrakopoulos; Chrysostomos Nicopoulos.
- Publication: Microprocessors and Microsystems102(2023),104938; DOI10.1016/j.micpro.2023.104938.
- Source: [publisher record and indexed text](https://www.sciencedirect.com/science/article/pii/S0141933123001825).
- Reviewed:2026-12-02. Publisher-indexed abstract, introduction and section excerpts read; direct full-text retrieval returned403. Implementation details and complete experiments were not independently inspected.

## Mechanism and comparison boundary

Combines runtime bus-invert encoding and zero gating with an offline weight-row
order selected to reduce switching. The reordering objective is expressed as a
traveling-salesman problem. This journal record is distinct from the existing
[same-author conference review](2023-peltekis-systolic-bus-invert.md).

Static layout plus dynamic control is therefore an established combination.
Its switching objective differs from grouping output columns for legal integer
Winograd paths. Both require numerical and dataflow checks; neither smaller
payloads nor fewer products establish whole-accelerator energy.

The inspected publisher introduction focuses on output-stationary execution.
Do not transfer its power fractions or quantitative savings to a different
array, dataflow or result-memory interface. Full-text method review remains
necessary before reproducing its precise permutation and coding baseline.
