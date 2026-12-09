# Memristor-based adaptive analog-to-digital conversion for efficient and accurate compute-in-memory

- Citation key: `hong2025adaptiveadc`.
- Authors: Haiqiao Hong; Zhiyuan Du; Mingrui Jiang; Ruibin Mao; Yuan Ren; Fuyi Li; Wei Mao; Muyuan Peng; Wei Zhang; Zhengwu Liu; Can Li; Ngai Wong.
- Publication: Nature Communications16,9749,6 November2025; DOI10.1038/s41467-025-65233-w.
- Source: [primary text](https://www.nature.com/articles/s41467-025-65233-w).
- Reviewed: 2026-12-10; refreshed from the earlier abstract-only review. **Focused primary method passages**: adaptive boundary optimization, programming and super-resolution; indexed PMC/publisher methods inspected. Direct full-text requests intermittently return a challenge. No reproduction.

## Mechanism and comparison limits

The disclosed workflow gathers output-distribution statistics, runs a modified
Lloyd–Max optimizer in software, then programs memristor conductances with
program-and-verify calibration. Inference uses the resulting boundaries.
Programmability is real hardware support; this workflow does not demonstrate
an autonomous per-current-block distribution estimator or its update cost.
In-situ drift recalibration is another operation, not evidence of such a loop.

Paired ADC outputs can disagree near a boundary; a super-resolution strategy
uses that disagreement to refine the assigned value. This supplies a concrete
converter-level technique, not only an adaptive-format label.

Treat threshold preparation, conductance programming, conversion and digital
reconstruction as separate costs. Converter/system figures on these resistive
CIM designs do not characterize our systolic or optional photonic backend.
Nonuniform code indices also need their declared reconstruction before a later
integer product; do not silently treat an index as a uniformly scaled operand.
