# Dissecting Tensor Cores via Microbenchmarks: Latency, Throughput and Numeric Behaviors

- Citation key: `sun2022dissecting`.
- Authors: Wei Sun; Ang Li; Tong Geng; Sander Stuijk; Henk Corporaal.
- Version: arXiv:2206.02874v3, 24 November 2022; DOI 10.1109/TPDS.2022.3217824.
- Source: [primary text](https://arxiv.org/html/2206.02874v3).
- Reviewed: 2026-12-10. **Focused primary reading**: Section VI, Table VI and Section VIII-A. Timings and reported numerical averages not reproduced.

## Mechanism and boundary

Section VI measures sparse MMA latency/throughput and describes compressed A,
metadata and B selection. It compares sparse K32 with dense K16 and sparse K16
with dense K8 as performance counterparts. Section VIII separately profiles
multiplication, inner-product addition and accumulation numerics using controlled
initialization and FP32/FP16 comparisons.

Sparse instruction microbenchmarking and numerical feature probing are already
established. Similar measured latency does not prove equal floating-point
functions. The inspected passages do not supply a bitwise equivalence theorem
for inserting zeros, changing metadata or compacting a reduction. This is a
bounded reading distinction, not proof of an unoccupied research direction.
