# Fast Fourier Transform LogiCORE IP Product Guide PG109: Finite Word Length Considerations

- Citation key: `amd2026fftscaling`.
- Authors: {AMD}.
- Source: [primary text](https://docs.amd.com/r/en-US/pg109-xfft/Finite-Word-Length-Considerations).
- Reviewed: 2026-12-10. **Focused primary reading**: Finite Word Length Considerations, PG109 v9.1. Product documentation, not a neural-network experiment.

## Mechanism and research boundary

The FFT core documents three choices: growing the unscaled representation,
a configured stage-scaling schedule, or automatic block-floating-point scaling.
The last option tracks scaling with a block exponent. The guide distinguishes
complex magnitude preservation from growth of separately stored components.

Consequently, automatic FFT range tracking and block exponents are established
hardware capabilities. They do not by themselves establish adaptive bit width,
neural output quality or lower energy. Any new neural FFT policy must outperform
this automatic control while charging retained data, scale propagation, butterfly
arithmetic and eventual conversions. The documented behavior does not describe
our accelerator or establish support for integer modes there.
