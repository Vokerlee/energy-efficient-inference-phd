# Coordinate Attention for Efficient Mobile Network Design

- Citation key: `hou2021coordinate`.
- Qibin Hou, Daquan Zhou and Jiashi Feng. CVPR 2021.
- Reviewed 21 December 2026. Focused reading of [Section 3.2 and equations (4)–(9)](https://openaccess.thecvf.com/content/CVPR2021/papers/Hou_Coordinate_Attention_for_Efficient_Mobile_Network_Design_CVPR_2021_paper.pdf#page=4).

## Graph structure

Each channel supplies two sets of spatial averages. Channel mixing and
nonlinear maps produce directional gates. Equation (9) multiplies the
original activation by both gates. Thus the original activation has a
third use beyond the two averaging operations.

## Limit for accelerator design

A hardware implementation can compute the averages before narrowing the
stored activation. Requiring all three uses to share a quantized copy is a
design decision. The architecture description supplies neither a mandatory
error budget on each sum nor a guarantee that controlling the means
preserves the final gated output.
