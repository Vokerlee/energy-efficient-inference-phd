# A Winograd-Convolution-Based Accelerator on FPGA for Real-time Object Detection with Effective On-chip Buffer Access Patterns

- Citation key: `lee2025winogradbuffer`.
- Authors: Keehyuk Lee; Mincheol Cha; Soosung Kim; Xuan Truong Nguyen; Hyuk-Jae Lee.
- Publication: IEEE International Conference on Consumer Electronics (ICCE), 2025.
- Source: [A Winograd-Convolution-Based Accelerator on FPGA for Real-time Object Detection with Effective On-chip Buffer Access Patterns](https://snu.elsevierpure.com/en/publications/a-winograd-convolution-based-accelerator-on-fpga-for-real-time-ob/). [DOI](https://doi.org/10.1109/ICCE63647.2025.10930191).
- Reviewed: 2026-12-05. Reading status: **Primary institutional abstract and bibliographic record only; full access-pattern/PTQ details unread.**

## Mechanism and comparison boundary

The institutional abstract combines Winograd with line-buffer access patterns for mixed kernel/stride cases, a tiled stride-two dataflow that reduces inter-layer reordering, and hardware-friendly PTQ on FPGA. Therefore fixing layout transitions across different convolution modes is already an explicit hardware problem with published implementations. This is a stronger comparator than a repeatedly materialized im2col baseline. The inspected abstract does not specify live range sensing, per-region precision or reusable source-format ownership. Its TinyYOLO demonstration does not validate generative-model quality or energy on another datapath.
