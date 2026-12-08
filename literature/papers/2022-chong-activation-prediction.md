# Bandwidth compression for neural network systems

- Citation key: `chong2022bandwidth`.
- Inventors: In Suk Chong; Xianglin Wang; Cheng-Teh Hsieh.
- Publication: US11516473B2, 29 November 2022; listed assignee Qualcomm.
- Source: [technical disclosure](https://patents.google.com/patent/US11516473B2/en).
- Reviewed: 2026-12-08. Focused description reading around Figures 12–14: rearrangement, prediction, residual coding and reconstruction. No implementation reproduced.

## Mechanism and comparison boundary

Discloses tiled activation rearrangement followed by spatial, min/max or
no-prediction modes. Neighbor prediction includes `L + U - UL`; min/max coding
stores residual magnitude and predictor choice. Selection can vary by sample
or group. Predictor metadata and subsequent coding are explicit.

Thus adaptive prediction, residual formation and switching to raw data are
already technical prior art. A cache experiment needs a specific numerical
and memory-service advantage beyond these mechanisms. This focused reading
does not establish the proposed lossy two-frame feedback contract or its absence
from the complete disclosure.

This is a patent disclosure, not a peer-reviewed hardware-energy measurement.
No legal, validity, infringement or freedom-to-operate conclusion is drawn.
