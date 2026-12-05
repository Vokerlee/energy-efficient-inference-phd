# Design and Optimization of Winograd Convolution on Array Accelerator

- Citation key: `lai2023arraywinograd`.
- Authors: Ji Lai; Lixin Yang; Dejian Li; Chongfei Shen; Xi Feng; Jizeng Wei; Yu Liu.
- Publication: Journal of Beijing Institute of Technology32(1),69–81,2023; DOI10.15918/j.jbit1004-0579.2022.094.
- Primary source: [journal page and abstract](https://journal.bit.edu.cn/jbit/en/article/doi/10.15918/j.jbit1004-0579.2022.094).
- Reviewed: 2026-12-05. **Primary abstract and indexed PDF excerpts only**. PDF/HTML full-text retrieval failed; multiplier decomposition, detailed widths and runtime control remain unread.

## Contribution and comparison boundary

The abstract describes an FPGA Winograd array, decomposition of kernels larger
than3×3 into3×3 pieces and configurable multiplication for different precisions.
Its evaluation concerns VGG16 and AlexNet. This is a hardware comparator for
combining convolution mapping and precision support, not evidence that such a
combination alone is novel.

The inspected material does not settle current-input autonomous range selection,
exact two-sided digit splitting, or the cost of switching banks on a modern
fixed-size matrix interface. Do not infer either their presence or absence.
Published comparative efficiency claims are not reproduced here and cannot be
transferred to another array, modern generative decoder or photonic backend.
