# Real-Time Coding With Limited Lookahead

- Citation key: `asnani2013lookahead`.
- Authors: Himanshu Asnani; Tsachy Weissman.
- Publication: IEEE Transactions on Information Theory 59(6), 3582–3606, 2013; DOI 10.1109/TIT.2013.2245396.
- Inspected source: [2011 preprint, version 1](https://arxiv.org/pdf/1105.5755v1), titled “On Real Time Coding with Limited Lookahead”.
- Reviewed: 2026-12-12. Focused Introduction and Section VII setup, equations 122–125, finite-memory assumptions, and Theorems 10–12 statements; ACOE proofs and reported computations not reproduced.

## Established apparatus and comparison boundary

Sequential coding with limited lookahead and costly side-information actions
is formulated using controlled Markov processes. Section VII specifies what
the encoder, actuator and decoder observe, including feedback and finite-memory
variants. Real-time information acquisition is therefore already within an
established decision-theoretic framework.

The inspected criterion uses expected average distortion and action cost.
It does not directly price numerical observer arithmetic, memory-bank service
or a per-invocation hard deadline. Finite-memory policies impose explicit
stationarity assumptions. A numerical application needs to preserve these
information structures and assumptions; merely adding paid observations or
finite memory is not a new general principle.
