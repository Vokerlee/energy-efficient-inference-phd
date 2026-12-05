# A Scalable Architecture for CNN Accelerators Leveraging High-Performance Memories

- Citation key: `hattink2020winograd`.
- Authors: Maarten Hattink; Giuseppe Di Guglielmo; Luca P. Carloni; Keren Bergman.
- Publication: HPEC 2020.
- Source: [author PDF](https://sld.cs.columbia.edu/pubs/hattink_hpec20.pdf).
- Reviewed: 2026-11-30. Status: **full-text focused reading**, refreshed Section III-A/B and Figures 1–3.

## Contribution and relevance

Implements Winograd with input/output row buffers, pretransformed weights and
high-bandwidth memory. Spatial output contributions are accumulated after
inverse transformation. Its unrolled variant can first combine multiple
contributions before transforming, trading additions against parallel resources.

The row-buffer schedule retains two overlapping input samples per iteration,
reducing read-port demand. Input 16-bit fixed point grows to 18 bits after the
transform; output contributions accumulate at 32 bits before truncation to 16.
Thus overlap retention, width growth and transform placement are all part of
the existing implementation, not automatically benefits of a new quantizer.

## Comparison boundary

Inverse-before-channel-sum execution and spatial partial-output retention are
already architectural techniques. A numerical experiment comparing these orders
must not claim the reordering itself as new. Fixed-point widths, buffering and
external-memory configuration differ from a BF16/FP32 matrix interface. The
review does not reproduce the FPGA performance measurements.


## Source-retention refresh —2026-12-06

Focused rereading of III-B–III-C: the row buffers retain rows from all input
features to avoid intermediate output spills while iterating output features.
Moving channel sums across the inverse is already an explicit resource tradeoff.
A K-stripe comparison must therefore charge source reloads across output panels
or the alternative partial-output residency. Buffer fit alone does not settle it.
