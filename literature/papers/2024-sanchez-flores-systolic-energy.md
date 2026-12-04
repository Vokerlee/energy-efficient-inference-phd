# Energy and Precision Evaluation of a Systolic Array Accelerator Using a Quantization Approach for Edge Computing

- Citation key: `sanchezflores2024systolicenergy`.
- Authors: Alejandra Sanchez-Flores; Jordi Fornt; Lluc Alvarez; Bartomeu Alorda-Ladaria.
- Publication: Electronics 13(14), 2822, 2024; DOI 10.3390/electronics13142822.
- Source: [publisher full text](https://www.mdpi.com/2079-9292/13/14/2822).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, §§2–4, especially partial-sum conversion and measurement methodology.

## Mechanism and comparison boundary

Compares FP16 and INT16 FPGA accelerator variants. CPU quantization prepares
operands before transfer. A shared SEL_SHIFT control selects conversion
between a wider MAC output and 16-bit partial-sum storage; narrowing and
expansion are separate datapath modules. A selectable shift is not evidence
of autonomous current-range or outlier estimation.

Ultra96-v2 measurements record programmable-logic voltage/current through
PMBus, subtract an idle-current baseline and repeat convolution workloads
for measurable intervals. This is physical FPGA instrumentation, distinct
from synthesis or software timing. The test scope is individual convolution
cases rather than a complete-network accuracy guarantee.

Useful for partial-sum lifetime, arithmetic/storage boundaries and explicit
measurement denominators. Both operand formats have 16 bits, so replacing
floating arithmetic does not itself halve operand bytes. Do not copy its
register-width derivation as a universal accumulation bound; reduction length,
signed range, preload and overflow policy must be checked independently.
