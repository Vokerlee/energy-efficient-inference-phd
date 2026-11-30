# Atalanta: A Bit is Worth a “Thousand” Tensor Values

- Citation key: `delmas2024atalanta`.
- Authors: Alberto Delmas Lascorz; Mostafa Mahmoud; Ali Hadi Zadeh; Miloš Nikolić; Kareem Ibrahim; Christina Giannoula; Ameer Abdelhadi; Andreas Moshovos.
- Publication: ASPLOS 2024; DOI 10.1145/3620665.3640356.
- Source: [author PDF](https://www.ece.mcmaster.ca/~ameer/publications/ASPLOS24-Atlanta.pdf).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§4.1–4.3 and §5 evaluation methodology, including table preparation and post-layout costing.

## Contribution and relevance

Atalanta losslessly compresses existing fixed-point quantized tensor values.
It maps each value to a subrange symbol and an offset, arithmetically codes
symbols, and stores offsets separately. A small probability/range table and
parallel coding engines avoid full-distribution arithmetic-coder complexity.
A software optimizer prepares per-tensor tables; activation tables use profiles
and reserve probability for values absent during profiling.

## Comparison boundary

This is a compression comparator after quantization, not a live precision
selector. The advertised small table does not make the complete parallel
encoder/decoder datapath free. Variable-length streams and chunk boundaries
also differ from a random-access convolution-window buffer.

Evaluation combines model traces, 65nm synthesis/place-and-route activity
estimates and a DRAM model, including codec overhead. These are not silicon
energy measurements or a cost model for a large on-chip-resident memory.
A prepared probability table must remain distinct from an algorithm learning
its statistics autonomously during execution. Results were not reproduced.
