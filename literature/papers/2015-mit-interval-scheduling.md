# Interval scheduling and weighted dynamic programming

- Citation key: `mit2015intervals`.
- Source: MIT 6.046J/18.410J teaching materials, Spring 2015.
- Course instructors: Erik Demaine, Srini Devadas and Nancy Lynch.
- Primary [Lecture 1 notes](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/ff2a7015ff913fc01f0381d8f5126a9a_MIT6_046JS15_lec01.pdf)
  and [Recitation 1 notes](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/7c15f31b5a1aa1991313d1b4544cc137_MIT6_046JS15_Recitation1.pdf).
- Reviewed 13 December 2026: Lecture 1 printed pages 2–5, interval definitions,
  Claim 2/exchange proof and weighted-DP discussion; Recitation 1 Section 1,
  printed page 1. Other lecture claims and course implementations not audited.

## Established baseline

Earliest-finish selection maximizes the number of compatible intervals.
Weighted intervals require a different objective; the notes give standard
dynamic programming and its predecessor-index recurrence. These are existing
algorithmic tools, not novel tensor schedulers.

For fixed-price one/two-unit matrix packets, selecting long packets reduces to
equal-length interval selection on a path. Multiple lengths or variable prices
need a new transfer argument, rather than assuming greedy optimality. A
full-lookahead optimal planner is a mandatory control, with acquisition and
state storage paid separately from its mathematical objective. No online neural
quality, native arithmetic equivalence or hardware timing is established here.
