# Enabling Scientific Computing on Memristive Accelerators

- Citation key: `feinberg2018scientific`.
- Authors: Ben Feinberg; Uday Kumar Reddy Vengalam; Nathan Whitehair; Shibo Wang; Engin Ipek.
- Publication: ISCA 2018.
- Source: [author PDF](https://bfeinberg.com/papers/isca-2018/paper.pdf).
- Reviewed: 2026-12-04; **full-text focused reading**, abstract and Sections V-B2, VII–VIII evaluation boundaries.

## Mechanism and relevance

Computational invert coding complements sufficiently dense mapped binary
columns, then recovers their original partial dot products using the input
bit-slice population count. This reduces required ADC range. The design also
exploits exponent locality, precision scheduling and heterogeneous crossbar
sizes for scientific linear algebra.

Absorbing an encoding into arithmetic plus output correction is therefore
established prior art. A digital activation-polarity proposal needs a precise
mechanism comparison rather than claiming that removing an explicit decoder
is new by itself.

## Evidence and limits

Its static binary-column mapping and ADC objective differ from selecting a
whole signed activation-vector polarity during inference. Density/ADC savings
are not digital-wire Hamming savings. The authors explicitly note that reduced
ADC conversion work need not shorten a synchronous operation's latency.

Evaluation combines component models and system simulation on sparse linear
solvers. No measured full-network energy result for a digital systolic array
or a photonic multiplier follows from these numbers. Polarity flags, signed
encoding, reconstruction, peripherals and exact arithmetic boundaries must be
priced separately before transferring the mechanism.
