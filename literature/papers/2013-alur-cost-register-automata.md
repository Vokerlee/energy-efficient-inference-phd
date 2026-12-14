# Regular Functions and Cost Register Automata

- Citation key: `alur2013costregister`.
- Authors: Rajeev Alur; Loris D’Antoni; Jyotirmoy Deshmukh; Mukund Raghothaman; Yifei Yuan.
- Publication: LICS 2013, 13–22; DOI10.1109/LICS.2013.65.
- [Primary text inspected](https://www.cis.upenn.edu/~alur/Lics13reg.pdf).
- Focused reading, 14 December 2026: Abstract, Introduction and Section II opening cost-grammar/model definitions and CRA opening definition; later expressive-equivalence proofs, decision procedures and experiments not audited or reproduced.

## Existing apparatus and transfer limits

Finite control together with cost registers over an infinite domain is an established computational model. The registers are write-only during the run; their values do not control transitions. A fixed number of registers therefore does not imply a fixed number of bits or a finite Boolean recognizer for a terminal cost comparison.

This is a strong baseline for summaries of numerical execution costs. Live precision guards that inspect such accumulated values require an explicit extended state/interface. Neither a new cost tuple nor ordinary register accumulation establishes a new apparatus.
