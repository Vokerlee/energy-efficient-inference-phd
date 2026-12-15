# Quack: packed stochastic-rounding source semantics

- Citation key: `quack2026packedrounding`.
- Authors: Dao-AILab/Quack contributors; implementation source.
- Revision: `ca3d0fc4189675ff6ca4a331d235b82c1e52d284`, 15 December 2026.
- Sources: [pinned rounding.py](https://github.com/Dao-AILab/quack/blob/ca3d0fc4189675ff6ca4a331d235b82c1e52d284/quack/rounding.py), [earlier upstream implementation report](https://github.com/pytorch/pytorch/issues/175409#issuecomment-5254339839).
- Reviewed: 2026-12-15. **Focused source reading:** header; `fma_rz_f32`, `_sr_scale_fma`, FP8 pair/quad software paths and constants, hardware wrapper comments/body, FP8 conversion dispatch. No imports, builds, SASS audit or reproduction of upstream hardware tests.

## Existing implementation and transfer boundary

The inspected FP8 software mapping shares a 16-bit word between a value and a partner using reversed bits. The quad wrapper supplies both halfwords. Source comments report matching device results; that claim was not independently verified here. The earlier upstream report explicitly describes limited hardware coverage.

Shared random storage therefore does not imply identical rounding events. Independence depends on the bits actually needed by each probability comparison. Scaling, subnormal handling and finite rounding remain part of the proof obligation. No target-device energy or neural quality is inferred.
