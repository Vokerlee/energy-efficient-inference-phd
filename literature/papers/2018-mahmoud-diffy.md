# Diffy: a Déjà vu-Free Differential Deep Neural Network Accelerator

- Citation key: `mahmoud2018diffy`.
- Authors: Mostafa Mahmoud; Kevin Siu; Andreas Moshovos.
- Publication: MICRO 2018, pp. 134–147; DOI `10.1109/MICRO.2018.00020`.
- Sources: [publisher](https://ieeexplore.ieee.org/abstract/document/8574537), [paper text mirror](https://www.academia.edu/76801572/Diffy_a_D%C3%A9j%C3%A0_vu_Free_Differential_Deep_Neural_Network_Accelerator), [bibliographic record](https://dblp.org/rec/conf/micro/MahmoudSM18.html).
- Screened: 2026-12-07; refreshed 2026-12-08. **Focused paper-text reading**, §§III-C, III-E and III-F, through the mirrored manuscript transcription. Publisher PDF not retrieved; results not reproduced.

## Mechanism and comparison boundary

Diffy extends Bit-Pragmatic. Raw anchors and differential products feed cascaded
output reconstruction; multiplexers allow ordinary convolution. The paper
discusses complete or partial row reconstruction to balance adders and buffers.

Deltas are produced after the layer's activation function and stored in activation
memory, avoiding repeated subtraction at each read. Groups of sixteen carry a
four-bit dynamically detected precision header. Its row-buffering scheme overlaps
current processing with loading and writing neighboring rows. Reconstruction,
buffering, producer-side subtraction and width detection are explicit hardware
mechanisms, not absent implementation details.

## Comparison boundary

Generic differential execution or compressed storage is already hardware prior.
Changing per-row BF16-to-INT scales, fixed-width systolic service and modern
generative workloads need separate comparison. The focused reading does not
establish matching arithmetic, exactness for our receiver, or a new contribution.
