# Basic Problems in Stability and Design of Switched Systems

- Citation key: `liberzon1999switchedsystems`.
- Authors: Daniel Liberzon; A. Stephen Morse.
- Publication: IEEE Control Systems Magazine 19(5), 59–70, October 1999; DOI `10.1109/37.793443`.
- Sources: [author manuscript](https://www.eng.yale.edu/controls/1999/basic.pdf); [institutional record](https://experts.illinois.edu/en/publications/basic-problems-in-stability-and-design-of-switched-systems/).
- Reviewed: 2026-12-11. **Focused primary-text reading**: introductory Problems A–C, common-Lyapunov and slow-switching discussion. Remaining theorem proofs and applications were not audited; no numerical reproduction or figure inspection.

## Established mechanism

Stability of each individual mode does not imply stability under arbitrary
switching. A common Lyapunov function is one route to a shared guarantee;
restricted switching and dwell time provide other routes. A common quadratic
function is not necessary in every stable case. The survey primarily treats
continuous-time dynamics; discrete implementations need their own conditions.

## Relevance and limits

This is prior art for composing stateful numerical modes. A precision,
scale or feedback change must specify retained state and transition semantics;
separate fixed-mode measurements do not establish the combined controller.

Do not treat the absence of a common quadratic certificate as proof of failure,
or apply a generic switched-linear counterexample directly to a nonlinear
quantizer with a proved bounded residual. State boundedness also differs from
receiving-product error and final network quality. Control/state-conversion,
hysteresis and reset costs require separate hardware accounting; the survey
does not establish an inexpensive neural precision controller or energy saving.
