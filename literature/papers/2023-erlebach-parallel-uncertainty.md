# Round-Competitive Algorithms for Uncertainty Problems with Parallel Queries

- Citation key: `erlebach2023parallel`.
- Authors: Thomas Erlebach; Michael Hoffmann; Murilo Santos de Lima.
- Algorithmica 85, 406–443 (2023); published online 15 September 2022.
- DOI `10.1007/s00453-022-01035-6`.
- [Primary open-access article](https://link.springer.com/article/10.1007/s00453-022-01035-6).
- Reviewed 14 December 2026: Introduction, Section 2 definitions and Proposition
  2.1 statement. Main algorithms and competitive proofs not audited/reproduced.

## Existing apparatus and transfer limits

Queries reveal uncertain interval values. Up to k queries run per round; later
rounds depend on earlier responses. Feasible query sets must certify the answer
for every remaining completion. Multiple problems may share input elements.
The authors distinguish finding an extremal value from identifying an attaining
element, and explain why small witness sets alone need not fill rounds well.

Thus parallel observation, shared inputs and answer-versus-witness distinctions
are established. Physical lane conflicts, source availability, buffering and
mandatory execution reads require separate service contracts. An abstract round
bound does not automatically price a tensor feeder or minimize total energy.
