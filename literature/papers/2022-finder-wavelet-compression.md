# Wavelet Feature Maps Compression for Image-to-Image CNNs

- Citation key: `finder2022waveletcompression`.
- Authors: Shahaf E. Finder; Yair Zohav; Maor Ashkenazi; Eran Treister.
- Publication: NeurIPS2022.
- Source: [proceedings](https://papers.neurips.cc/paper_files/paper/2022/hash/81f19c0e9f3e06c831630ab6662fd8ea-Abstract-Conference.html); [primary PDF](https://proceedings.neurips.cc/paper_files/paper/2022/file/81f19c0e9f3e06c831630ab6662fd8ea-Paper-Conference.pdf).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections3–4, including Eqs.8–12 and limitations; experiment-training context in Section5.

## Mechanism and relevance

WCC applies Haar decomposition, joint top-k selection across channels and
quantization before pointwise convolution, then restores positions and applies
the inverse. The same spatial selection across channels enables compressed
computation without changing channel weights. Selection is input dependent,
not an offline-only mask.

## Transfer limits

Reported experiments use quantization-aware training and learned clipping;
the paper also discusses post-training applicability. Lack of retraining alone
therefore does not establish a new principle. Ordinary spatial convolutions do
not inherit pointwise commutation. Hardware-friendly additions are discussed,
but there is no target-array energy validation. Global selection, buffering,
quantization and inverse work remain relevant implementation costs.
