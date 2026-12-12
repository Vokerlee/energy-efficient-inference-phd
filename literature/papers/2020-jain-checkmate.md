# Checkmate: Breaking the Memory Wall with Optimal Tensor Rematerialization

- Citation key: `jain2020checkmate`.
- Authors: Paras Jain; Ajay Jain; Aniruddha Nrusimha; Amir Gholami; Pieter Abbeel; Kurt Keutzer; Ion Stoica; Joseph E. Gonzalez.
- Version: MLSys 2020, Proceedings of Machine Learning and Systems 2.
- Source: [primary text](https://proceedings.mlsys.org/paper_files/paper/2020/file/0b816ae8f06f8dd3543dc3d9ef196cab-Paper.pdf).
- Reviewed: 2026-12-12, focused Introduction and Sections 4.1–4.4: graph, retention/recomputation variables and memory constraints; original results not reproduced.

## Established apparatus and comparison boundary

Formalizes tensor rematerialization for general computation DAGs with
nonuniform operator memory sizes and computation costs. A mixed-integer
schedule chooses which values to retain and which operators to recompute
under a memory budget. Dependencies must be available before execution.

A cost-aware graph/memory framework is already established in ML systems.
Adding a tensor cache, checkpointing or an optimizer is not sufficient novelty.
The inspected formulation uses specified operator values and costs; alternative
encodings, causal precision decisions and numerical contracts need explicit
model extensions and transfer checks. They could also be encoded by expanding
the graph, so absence from this formulation is not proof of expressive
impossibility. New work needs useful structure or predictive results, not
just a larger optimization problem.
