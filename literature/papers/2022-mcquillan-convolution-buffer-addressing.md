# Buffer addressing for a convolutional neural network

- Citation key: `mcquillan2022bufferaddress`.
- Authors: Colin McQuillan; Daniel Barnard; Clifford Gibson.
- Publication: EP4030302A1, published 2022-07-20; priority 2016-10-06.
- Primary text: [publisher/source](https://patents.google.com/patent/EP4030302A1/en).
- Reviewed: 2026-12-02. First addressing implementation, packed-word discussion and claims 1–8; no implementation reproduction.

## Mechanism and comparison boundary

The disclosure spreads convolution inputs across SRAM banks using layer/filter dimensions. Its first mapping includes
`bank = (x*P + p + y*m*P) mod NB`, with separately padded row addressing.
The description also covers variable packing of planes/spatial values into words and format control between layers.

This is a direct baseline for kernel-dependent bank rotation, including packing-aware configuration. Those mechanisms alone are not new contributions. A proposed extension must separately establish its numerical encoding contract, legal ports/routing and benefit against this baseline. The inspected disclosure is not a measured energy result for our target; no legal interpretation is made.
