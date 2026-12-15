# Sequential Experimental Design for Transductive Linear Bandits

- Citation key: `fiez2019transductive`.
- Authors: Tanner Fiez; Lalit Jain; Kevin G. Jamieson; Lillian Ratliff.
- Publication: NeurIPS 2019, volume 32.
- Source: [primary paper](https://proceedings.neurips.cc/paper_files/paper/2019/file/8ba6c657b03fc7c8dd4dff8e45defcd2-Paper.pdf).
- Reviewed: 2026-12-15. Sections 1–3, Algorithm 1 and Theorems 1–2 statements; proofs and experiments not reproduced.

Separates measurement vectors from candidate decisions. RAGE allocates noisy
linear observations to eliminate candidates using pairwise differences.
Assumptions include known features, independent mean-zero sub-Gaussian noise
and a spanning measurement family; the lower bound specializes to Gaussian noise.

Decision-directed calibration is therefore existing machinery. Applying it to
accelerator comparisons still requires valid activity features, legal probes
and justified noise. Changed numerical trajectories are not automatically
zero-mean measurement noise. Sample count is not total calibration cost.
