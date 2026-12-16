# New Tools for Peak Memory Scheduling

- Citation key: jin2023peakmemory.
- Authors: Ce Jin, Manish Purohit, Zoya Svitkina, Erik Vee, Joshua R. Wang.
- Version: arXiv:2312.13526v1, December 2023.
- Source: [primary text](https://arxiv.org/html/2312.13526v1).
- Reviewed: 2026-12-16. Computation-graph memory model and its reduction to a weighted node-sum graph, Section 4. Complexity results checked in the abstract.

A serial computation-graph schedule holds operator outputs until their last
consumers. The memory model also charges output allocation and temporary
workspace during the current operator. Section 4 converts this to a
node-sum DAG with distinct allocation and release events. In particular,
an output with multiple consumers has a release node ordered after all of
them. The paper develops dominant schedules and algorithms for specific
graph classes, while establishing hardness even for restricted graph
families.

This provides a baseline for comparing the memory consequences of a
lowering. With fixed payload widths, loads and frees of packed source
panels or transformed coordinates can be staged as weighted events.
Numerical acceptance by multiple readers, information about encoded
sizes when a write must be admitted, and service at a physical bank
or link need separate inputs when transferring these scheduling tools
to a matrix/vector pipeline.
