# ProximalSolvers.jl: cached linear images and finite-error acceptance

- Citation key: `proximalsolvers2026cachedimages`.
- Organization: ProximalSolvers.jl contributors.
- Type: primary implementation; commit `10d2ed56bbfbfd46ad7f772b739f3d2b98ccbf01`, 26 November 2026.
- Sources: [accelerated iteration](https://github.com/mlakolar/ProximalSolvers.jl/blob/10d2ed56bbfbfd46ad7f772b739f3d2b98ccbf01/src/solvers/accelerated_proximal_gradient_descent.jl#L98), [image/error machinery](https://github.com/mlakolar/ProximalSolvers.jl/blob/10d2ed56bbfbfd46ad7f772b739f3d2b98ccbf01/src/solvers/image_models.jl#L69).
- Reading: cache state, extrapolation, image-error constants and acceptance/fallback paths, 2026-12-12; source inspection only, no Julia execution or independent proof audit.

## Mechanism and comparison boundary

Accelerated proximal iteration retains linear images of recent states and
forms an extrapolated image by vector operations, avoiding a fresh product
at that extrapolated state. Loss-specific nonlinear evaluation uses the image.

Acceptance includes allowances for cached-image, extrapolation, reduction
and product errors. An inconclusive cheap test can request a fresh product;
its ambiguity can still cause rejection. Bounds assume specified IEEE
arithmetic, dot-product behavior and gradual underflow.

Thus cached affine evaluation combined with finite-error safeguards already
exists in software. Transferring that pattern to a neural block is not by
itself a novel method. Activation-code selection, final neural output contracts
and a complete accelerator cost comparison remain separate questions. Source
comments describe intended guarantees; this review does not certify their
implementation or infer hardware speed/energy.
