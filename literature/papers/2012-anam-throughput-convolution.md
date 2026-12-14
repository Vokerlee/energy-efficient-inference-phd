# Throughput Scaling Of Convolution For Error-Tolerant Multimedia Applications

- Citation key: `anam2012throughputconv`.
- Mohammad Ashraful Anam; Yiannis Andreopoulos.
- IEEE Transactions on Multimedia, 2012; author preprint arXiv:1201.3018v1.
- [Primary text](https://arxiv.org/pdf/1201.3018v1).
- Reviewed 14 December 2026: Sections II and III.A opening, plus abstract. Remaining derivations and experiments not audited or reproduced.

## Existing adaptive execution layer

An external layer quantizes and packs input blocks, executes an existing
convolution kernel and unpacks results. Block statistics select throughput
and distortion settings during execution; this is not solely offline setup.
The underlying convolution core can remain unchanged.

This is prior for input-adaptive convolution packing and an explicit compute-
dominated processing scope. It does not certify fixed-array FP8/FP32 behavior,
physical energy or final neural task quality. Its statistical distortion
criterion must not be substituted for an exact comparison with a particular
encoded reference implementation.
