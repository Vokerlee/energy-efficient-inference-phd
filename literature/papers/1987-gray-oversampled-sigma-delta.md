# Oversampled Sigma-Delta Modulation

- Citation key: `gray1987oversampled`.
- Robert M. Gray. IEEE Transactions on Communications 35(5), 481–489, 1987.
- DOI `10.1109/TCOM.1987.1096814`.
- [Indexed primary scan](https://lab.semi.ac.cn/library/upload/files/2017/5/17154323998.pdf#page=80),
  [CNRS bibliographic record](https://pascal-francis.inist.fr/vibad/index.php?action=getRecordDetail&idt=8333455&lang=fr).
- Reviewed 15 December 2026: indexed primary abstract/introduction and
  concluding modulo-model passages only. Complete proofs, figures and
  rate-distortion derivations were not audited or reproduced.

## Existing apparatus and comparison boundary

The paper analyzes a first-order sigma-delta loop without replacing its
quantization error by independent additive noise. For constant input, a
modulo representation connects the state dynamics with circle rotations
and uniform quantization.

Modulo state and exact nonlinear sigma-delta representations are therefore
classical. Renaming them as a new numerical-state theory is insufficient.
The inspected passages concern a specific constant-input modulator, not
arbitrary changing activation streams or precision schedules. A finite-source
nearest-even state-count claim still needs its own declared input interface,
rounding convention and continuation proof. This limited reading establishes
neither that claim nor its absence from adjacent literature. No converter
performance result is used as matrix-accelerator energy or throughput.
