# The Singular Values of Convolutional Layers

- Citation key: `sedghi2019convolutionsingular`.
- Hanie Sedghi; Vineet Gupta; Philip M. Long. ICLR 2019.
- [Primary, arXiv v2](https://arxiv.org/html/1805.10408v2).
- Reviewed 15 December 2026: Introduction's boundary and stride assumptions,
  analysis overview, Section 2.2 through Theorem 6 and Lemma 7. Remaining
  proofs, regularization experiments and implementation were not audited.

## Contribution and boundary

Fourier transformation reduces the spectrum of a multichannel convolution
to spectra of small channel matrices. The exact characterization concerns
unit-stride, wraparound convolution. The authors distinguish this operator
from practical zero-padded or cropped convolutions. A reshaped kernel matrix
does not generally have the spectrum of the complete spatial operator.

## Relevance

This is an established structural comparator for receiving-error analysis.
Spatial weight sharing can support representations beyond an arbitrary dense
Gram matrix. A local quantization-error certificate must retain its actual
boundary rule, source dependence and arithmetic. Neither a periodic spectrum
nor a source norm alone establishes the error of a particular cropped layer.
