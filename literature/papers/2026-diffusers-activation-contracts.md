# Diffusers quantization choices for the inputs to a linear layer

- Citation key `diffusers2026activationcontracts`.
- Hugging Face Diffusers. [torchao](https://huggingface.co/docs/diffusers/quantization/torchao) and [Nunchaku Lite](https://huggingface.co/docs/diffusers/en/quantization/nunchaku). Living implementation guides, consulted 25 December 2026.
- Scope. FLUX.1-dev transformer example, available configurations, module replacement and runtime kernels. No checkpoint, benchmark or kernel was run.

## What changes at the layer

The torchao example uses Int4WeightOnlyConfig with groups of 128 in
the transformer. It requests a low-bit weight representation. A separate
configuration requests dynamic INT8 activations with INT8 weights.
Neither the checkpoint size nor the weight width determines the data
type of each activation on a graph edge.

Nunchaku Lite assigns individual linear targets to an AWQ-style
INT4 weight-only path with 16-bit activations or to an SVDQ W4A4
path. The latter uses low-rank correction and supports distinct INT4
and NVFP4 variants. A target belongs to one method. A reader must
check which modules were actually listed for a particular model.
The target-list example is a schema, not a census of deployed layers.

## Use

Separate residual storage, matrix input conversion and the additional
correction path when comparing costs. See the [underlying SVDQuant
paper](2025-li-svdquant.md) and the [accelerator instruction example](2026-aws-neuron-mx-pair.md).
