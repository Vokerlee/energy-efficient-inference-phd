# MX+: Pushing the Limits of Microscaling Formats for Efficient Large Language Model Serving

- Citation key `lee2025mxplus`.
- Jungi Lee, Junyong Park, Soohyun Cha, Jaehoon Cho and Jaewoong Sim. [Primary preprint](https://arxiv.org/html/2510.14557v1), 2025.
- Reading scope. Abstract and introduction on the outlier encoding. Kernel costs and performance not independently checked.

## Role

When block scaling determines the exponent of an outlier, its own exponent field can carry more significand information. This is a precedent for deriving useful bits from restrictions on legal blocks.

In the [independent record test](../../notes/core/when-four-bits-can-include-the-scales.pdf) a maximum also restricts the allowed inputs, but it supplies disjoint scale witnesses for a lower bound. The storage code leaves the already chosen numerical values unchanged.
