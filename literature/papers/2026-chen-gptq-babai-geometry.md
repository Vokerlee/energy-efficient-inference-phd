# The Geometry of LLM Quantization: GPTQ as Babai's Nearest Plane Algorithm

- Citation key: `chen2026gptqbabai`.
- Jiale Chen; Yalda Shabanzadeh; Elvir Crnčević; Torsten Hoefler;
  Dan Alistarh. ICLR 2026; arXiv:2507.18553v4, 13 May 2026.
- [Versioned primary text](https://arxiv.org/html/2507.18553v4),
  [version history](https://arxiv.org/abs/2507.18553).
- Reviewed 15 December 2026: Section 3.1, Section 4.1/Theorem 1,
  Section 4.3/Theorem 4 main-text explanation and Section 4.4/Theorem 5
  statement. Appendix proofs, applications, kernels and experiments were
  not audited or reproduced.

## Established geometry and transfer conditions

The paper maps calibrated weight reconstruction to a lattice problem and
identifies order-aligned GPTQ with Babai without basis reduction. Matching
feasible integer domains is essential; the stated worst-case error bound
requires no clipping. The setup assumes full-column-rank calibration inputs
and scales fixed before updates. The main text also identifies a redundant
Babai/GPTQ composition; its appendix proof was not checked.

This is a strong existing apparatus for receiver-weighted rounding. A live
activation application does not establish novelty merely by changing the
quantized operand. Finite-source ordering, rank-deficient maps, adjacent-code
constraints and preparation costs need explicit comparison. The inspected
bound does not by itself certify every-input ordering between two precisions,
native hardware arithmetic or task accuracy. No inference speed or energy
result is inferred from this focused theoretical reading.
