# MAC processing pipeline having conversion circuitry, and methods of operating same

- Citation key: `ware2024winogradconversion`.
- Inventors: Frederick A. Ware; Cheng C. Wang.
- Publication: US12008066B2, 2024-06-11; priority 2019-10-02.
- Primary text: [published patent](https://patents.google.com/patent/US12008066B2/en).
- Reviewed: 2026-12-02. Focus: Figures 2C, 3C–4F description and claims 1–7; no implementation reproduction.

## Mechanism and boundary

Hardware finds a block's largest exponent, delays data during that search, aligns fractions, executes fixed-point Winograd transformations, then converts back before floating-point MACs. The description includes memory segmentation and pipeline overlap.

Thus runtime float-to-fixed conversion around Winograd is established technical disclosure. It does not establish a lossless BF16 exponent-span guard, our fixed-width interface or generative-model quality. Illustrative timing is not measured target performance; no legal interpretation is made.
