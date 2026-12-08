# Winograd Convolution for DNNs: Beyond linear polynomials

- Citation key: `barabasz2019polynomials`.
- Authors: Barbara Barabasz; David Gregg.
- Version: arXiv1905.05233v2,25June2019; author preprint.
- Sources: [record](https://arxiv.org/abs/1905.05233), [full text](https://arxiv.org/html/1905.05233v2).
- Reviewed: 2026-12-08. Focused primary reading: Sections2.1–2.3 and3.1–3.2.

## Mechanism and relevance

Higher-degree polynomial factors enlarge the transform family beyond linear-point
Toom–Cook constructions. Repeated favorable points in the internal subproblem
can improve numerical behavior while adding real products. Tables1–3 compare
product counts and accuracy, including configurations at equal products per
output but different tile sizes. This is a stronger algorithmic comparator than
assuming tile size and dtype determine every available Winograd tradeoff.

The random-data study uses FP64 direct convolution as reference. The network
study uses VGG16 and2,000 ImageNet images; FP16/BF16 are simulated through
single-precision computation and casts. They are not measurements of a specific
accelerator accumulation graph.

## Evaluation boundary

The reported recognition/product-count tradeoff does not establish SRAM traffic,
fixed-array issue counts, total energy or generative-decoder quality. The inspected
sections do not supply a live activation range controller. Compare additional
transforms with matched numerical quality, implementation arithmetic, linear
transform cost and actual padded matrix interfaces; fewer inner products alone
cannot select an energy-efficient hardware path. No result was reproduced here.
