# Integrating active sensing into reactive synthesis with temporal logic constraints under partial observations

- Citation key: `fu2015activesensing`.
- Authors: Jie Fu; Ufuk Topcu.
- Version: ACC 2015, 2408–2413; inspected arXiv:1410.0083v1 (2014); DOI 10.1109/ACC.2015.7171093.
- Source: [primary text](https://arxiv.org/pdf/1410.0083v1).
- Reviewed: 2026-12-12. Focused Introduction, sensing-action definition/Assumption 1 and Section III belief-revision strategy plus Assumption 2; correctness proof and experiments not reproduced; no reproduction.

## Established apparatus and comparison boundary

Combines a control strategy with sensing actions that refine the current
belief when available information does not support progress. Sensing queries
need not reveal the entire state. The inspected strategy minimizes a count of
sensing steps through a belief-revision construction, subject to sufficient
sensor availability for avoiding dead ends.

On-demand information acquisition before a decision is already an established
mechanism. The inspected pure sensing actions leave the physical predicates
unchanged; the authors explicitly allow state-changing observations to be
modeled as ordinary control actions. Hardware side effects therefore do not
establish that this general framework cannot express the situation.
Unequal numerical acquisition costs, buffering, finite arithmetic and final
quality need explicit application contracts. The sensing-count objective is
not a validated accelerator-energy model.
