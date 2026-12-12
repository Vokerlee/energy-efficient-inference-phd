# Hyperblock Floating Point: Generalised Quantization Scheme for Gradient and Inference Computation

- Citation key: `nascimento2023hyperblock`.
- Authors: Marcelo Gennari do Nascimento; Victor Adrian Prisacariu;
  Roger Fawcett; Martin Langhammer, as listed on the author publication page.
- IEEE/CVF Winter Conference on Applications of Computer Vision,2023.
- [Primary author abstract and metadata](https://www.robots.ox.ac.uk/~lav/Papers/gennaridonascimento_etal_wacv2023/gennaridonascimento_etal_wacv2023.html).
- [Proceedings PDF](https://openaccess.thecvf.com/content/WACV2023/papers/do_Nascimento_Hyperblock_Floating_Point_Generalised_Quantization_Scheme_for_Gradient_and_Inference_WACV_2023_paper.pdf).
- Reviewed13December2026: **author abstract and metadata only**. The proceedings
  PDF could not be opened; detailed algorithms, rounding semantics and proofs
  were not audited. Do not silently promote search excerpts to full-text evidence.

## Existing multi-use grouping principle

The abstract describes sharing exponents across depth and batch dimensions
to quantize tensors once and reuse them during backpropagation. Choosing
groups to avoid redundant quantization passes is thus an explicit prior.

It is a mandatory comparison for representations serving multiple tensor
uses. The abstract does not establish exact original-source codes for each
independently selected current-range quantizer, arbitrary overlapping groups,
or causal group updates. Those distinctions remain questions for full-text
inspection, rather than established differences. Training-quality claims and
memory-bandwidth benefits were not reproduced.
