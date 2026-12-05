# WiFlow: A Precision-Scalable DNN Training Accelerator Through Winograd Algorithm and Dataflow Co-Design

- Citation key: `wang2026wiflow`.
- Authors: Hui Wang; Jinming Lu; Rui Ding; Weize Ma; Zhongfeng Wang; Jun Lin.
- Publication: IEEE Transactions on Circuits and Systems I: Regular Papers, 73(4), 2659–2672; April 2026 issue.
- Source: [WiFlow: A Precision-Scalable DNN Training Accelerator Through Winograd Algorithm and Dataflow Co-Design](https://doi.org/10.1109/TCSI.2025.3621728). [DBLP metadata](https://dblp.uni-trier.de/rec/journals/tcasI/WangLDMWL26.html); [indexed abstract](https://lacuna.tiptreesystems.com/work/wiflow-a-precision-scalable-dnn-training-accelerator). DOI/Crossref verifies Jinming Lu and the 2026 issue; an abstract mirror differs on the name/date.
- Reviewed: 2026-12-05. Reading status: **Metadata plus secondary indexed abstract only; primary IEEE full text is inaccessible. Detailed runtime precision policy and HARM scheduling are unread.**

## Mechanism and comparison boundary

The indexed abstract describes cross-phase Winograd operand sharing for training, FP16/BF16/INT8/INT4 support, channel augmentation, interleaved block execution and hierarchical memory reuse. These are close comparison dimensions for precision/transform/dataflow combinations. They do not establish, from the inspected abstract, a calibration-free current-activation policy or its absence. Training and synthesized/FPGA results cannot be transferred to inference energy. Obtain the actual scheduling and precision rules before asserting a narrower difference.
