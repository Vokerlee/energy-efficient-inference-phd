# Karatsuba Algorithm Revisited for 2D Convolution Computation Optimization

- Citation key: `wang2025karatsuba`.
- Authors: Qi Wang; Jianghan Zhu; Can He; Shihang Wang; Xingbo Wang; Yuan Ren; Terry Tao Ye.
- Publication: Entropy27(5):506,2025; DOI10.3390/e27050506.
- Primary source: [publisher full text](https://www.mdpi.com/1099-4300/27/5/506).
- Reviewed: 2026-12-01. Focus: Sections3–5: polynomial construction, overlap geometry, operation counts and FPGA evaluation.

## Contribution and comparison boundary

The method computes full polynomial convolution on small input tiles,
then overlaps partial output tiles and trims boundaries for valid output.
For a3×3 input/kernel pair it uses36 multiplications and produces a5×5
partial output. The paper compares amortized work per effective output,
not36 products against one ordinary four-output Winograd tile.

FPGA tests include LUT-only unpipelined and DSP-enabled pipelined settings.
The latter has equal pipeline throughput for the compared basic modules;
resource savings do not directly establish lower neural inference energy.

This is existing integer fast-convolution hardware. Evaluate its overlap
buffers, accumulator updates and intermediate widths before transferring
it to a fixed matrix interface. It does not validate our guarded
five-product valid two-output identity, whose geometry differs. Conversely,
fewer multiplications, integer transforms or hardware implementation alone
cannot establish novelty. Published results were not reproduced here.
