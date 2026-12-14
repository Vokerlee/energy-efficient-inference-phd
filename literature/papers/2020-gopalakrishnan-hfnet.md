# HFNet: A CNN Architecture Co-designed for Neuromorphic Hardware With a Crossbar Array of Synapses

- Citation key: `gopalakrishnan2020hfnet`.
- Roshan Gopalakrishnan; Yansong Chua; Pengfei Sun; Ashish Jith Sreejith Kumar; Arindam Basu.
- Frontiers in Neuroscience 14, 907, 2020; DOI: `10.3389/fnins.2020.00907`.
- [Primary article](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2020.00907/full).
- Reviewed 14 December 2026: Sections 2.1 and 2.2.1, Figure 4 and its footprint argument. Network experiments and mapping software not reproduced.

## Existing footprint and mapping analysis

Toeplitz and block mappings trade input repetition against weight placement.
The paper explicitly minimizes the required input footprint for fixed output
area, including a square-region argument. This is prior for halo-aware
rectangular crossbar packing, not an unexplored geometric principle.

The broader work co-designs network architectures. Its stated full-precision
scope excludes low-precision synapse and variability constraints. A mapping
formula therefore does not certify native finite-format arithmetic, and core
counts are not energy measurements for another device.
