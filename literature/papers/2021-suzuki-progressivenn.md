# ProgressiveNN: Achieving Computational Scalability with Dynamic Bit-Precision Adjustment by MSB-first Accumulative Computation

- Citation key: `suzuki2021progressivenn`.
- Authors: Junnosuke Suzuki; Tomohiro Kaneko; Kota Ando; Kazutoshi Hirose; Kazushi Kawamura; Thiem Van Chu; Masato Motomura; Jaehoon Yu.
- Publication: IJNC 11(2), 338–353, 2021; DOI10.15803/ijnc.11.2_338.
- Sources: [publisher](https://www.jstage.jst.go.jp/article/ijnc/11/2/11_338/_article/-char/en), [article PDF mirror](https://scispace.com/pdf/progressivenn-achieving-computational-scalability-with-273c4lopqn.pdf).
- Reviewed: 2026-12-06. Focused full-text reading: Sections3.1–3.4 and hardware discussion. Publisher PDF access failed; inspected the journal article through its mirror.

## Mechanism and comparison

BWB weight representation supports accumulative MSB-first inference. Precision-specific batch-normalization retraining restores low-bit accuracy. Section3.4 uses classification-output entropy and prepared thresholds to adjust precision for the next similar sequential input. Threshold selection balances validation loss and a linear bit-width cost model.

Progressive execution and input-dependent precision are established. This method uses prepared network-dependent quantities; it does not demonstrate a calibration-free local residual-norm certificate. Its serial-bit cost model cannot price K256/N128 parallel products, weight reloads, residual retention or Winograd inverse state. Those differences require measured comparison, rather than a claim that progressive refinement itself is novel.
