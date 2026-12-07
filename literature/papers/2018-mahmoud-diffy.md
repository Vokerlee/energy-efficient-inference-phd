# Diffy: a Déjà vu-Free Differential Deep Neural Network Accelerator

- Citation key: `mahmoud2018diffy`.
- Authors: Mostafa Mahmoud; Kevin Siu; Andreas Moshovos.
- Publication: MICRO 2018, pp. 134–147; DOI `10.1109/MICRO.2018.00020`.
- Sources: [publisher abstract](https://ieeexplore.ieee.org/abstract/document/8574537), [author lightning-talk description](https://www.youtube.com/watch?v=xE2BOnMXlac), [bibliographic record](https://dblp.org/rec/conf/micro/MahmoudSM18.html).
- Screened: 2026-12-07. **Abstract screening only**; primary full implementation details not accessed. Results not reproduced.

## Mechanism and comparison boundary

Exploits spatial correlation in computational-imaging CNN activations through
differential convolution. Deltas replace much of the original activation
representation in storage, communication and computation. Its abstract compares
storage and bandwidth with both profiled layer precision and dynamic per-group
precision controls.

This is direct hardware prior for combining activation differences, less
communication and reduced arithmetic. Spatial differential processing cannot
be claimed as new merely because the target application is generative imagery.

Retrieve the full paper before comparing reset/granularity rules, buffers,
numeric exactness or predictor costs. The abstract does not establish those
details or performance on modern video transformers. Different workloads may
justify a specific new mechanism, but not a generic reuse claim.
