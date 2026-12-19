# Distributed Scalar Quantization for Computing

Vinith Misra, Vivek K. Goyal and Lav R. Varshney.
[IEEE Transactions on Information Theory, 2011](https://doi.org/10.1109/TIT.2011.2158882).
[Author manuscript](https://arxiv.org/pdf/0811.3617).

The authors design scalar encoders for the mean squared error of a
downstream function. Example 4 uses the maximum of independent uniform
sources. Away from ties the derivative of the maximum with respect to a
coordinate is one when that coordinate wins and zero otherwise. The
conditional probability of winning varies across a coordinate's range.
This makes the high-resolution point density depend on the input value.

A worst-case decision guarantee requires separate analysis of rare inputs
and of any computation shared by encoders before storage.

Reading scope was the abstract and Example 4. The collaboration results
and asymptotic proofs were not audited.
