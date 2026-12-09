# Quantize the Keys, Audit the Values: Retained-State Certificates for KV-Cache Compression

- Citation key: `anonymous2026retainedstate`.
- Authors/status: anonymous ICLR2027 submission25277; under review, not an accepted publication.
- Sources: [primary forum](https://openreview.net/forum?id=ezYCsakKyn); [secondary mirror](https://acceptodds.com/papers/iclr2027-25277).
- Reviewed: 2026-12-09. **Secondary abstract, reviews and author-reply mirror only.** Official forum/PDF access was challenged; API requests returned403. Primary manuscript and proofs not verified.

## Reported mechanism and comparison boundary

The mirror describes compact key-error envelopes and value residual/norm
receipts, enabling per-query certificates after original entries are discarded.
With keys fixed, value-refinement pages give additive certificate reductions.
This concerns the bound, not guaranteed monotonic actual-error reduction.

The discussion includes packed serving, fused kernels and online refinement;
do not label the proposal merely offline. Author replies describe loose key
bounds and output centering, identifying limitations to investigate rather
than proving a universal obstacle to joint key/value allocation.

These are secondary, unreproduced descriptions of a submitted mechanism.
They establish a close comparison lead, not verified theorem coverage or a
reason to reject every hardware-constrained certificate. Primary reading remains
necessary before relying on its exact guarantees or asserting a new gap.
