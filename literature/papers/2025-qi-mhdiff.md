# MHDiff: Memory- and Hardware-Efficient Diffusion Acceleration via Focal Pixel Aware Quantization

- Citation key: `qi2025mhdiff`.
- Authors: Chunyu Qi; Xuhang Wang; Ruiyang Chen; Yuanzheng Yao; Naifeng Jing; Chen Zhang; Jun Wang; Zhihui Fu; Xiaoyao Liang; Zhuoran Song.
- Publication: DAC2025, official research-manuscript presentation; final DOI/pages not verified here.
- Source: [official conference description](https://62dac.conference-program.com/presentation/?id=RESEARCH535&sess=sess110).
- Reviewed:2026-12-07. **Official conference-description screening only**. Full paper and artifact not accessed; no results reproduced.

## Screened mechanism and comparison boundary

The description identifies high-precision focal pixels from the first layer, adapts the selection across layers and uses lower precision elsewhere. A packing module and PE array address utilization. It explicitly motivates avoiding repeated reconstruction traffic in differential diffusion execution.

Spatially selective precision, mixed-precision packing and reduced reconstruction traffic are relevant prior hardware directions. The description does not establish whether selection parameters are prepared offline, how later-layer pixels are chosen, what “finetunes” entails, or the live statistics and quality protocol. Do not invent a training-free or calibration-free mechanism from this short description.

Compare the exact selection and packing semantics before proposing a focal-region variant. Its stated traffic motivation also limits claims that temporal differences automatically save energy. Relevance to our current K-group admission is conditional; full-text policy, memory lifetime and energy breakdown remain follow-ups.
