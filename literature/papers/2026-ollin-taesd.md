# Tiny AutoEncoder for Stable Diffusion

- Citation key: `ollin2026taesd`.
- madebyollin. TAESD implementation, October 2026 revision.
  [Pinned code](https://github.com/madebyollin/taesd/blob/fdbae2df989db95761f482efb8977e1182fb68d2/taesd.py#L8-L57) ·
  [model card and weights](https://huggingface.co/madebyollin/taesd/tree/614f76814bbe30edbe2e627ace1c2234c81a2c0e).
- Reading scope: convolution helper, residual block, ordinary decoder
  sequence and the model card. These are implementation sources.

## A decoder with a nonnegative convolution input

The final residual block uses 64 channels. Its third convolution
takes the result of a ReLU. The skip is an identity and the block
returns the ReLU of the sum. A separate RGB projection follows.
This permits a study of signed and unsigned activation fields at
an interface where negative inputs are excluded by construction.

A difference at an internal dot product might disappear during
addition, rounding or rectification. Test the required packet after
these stages. An independent skip and convolution operand describe
a reusable subgraph interface. The full block instead produces both
from one input. Check reachability before transferring a worst-case
claim to that block. The source does not specify a W8A4 policy.
