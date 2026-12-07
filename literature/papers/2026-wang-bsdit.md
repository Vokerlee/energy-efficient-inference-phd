# BSDiT: Bit-Serial Diffusion Transformer Acceleration With Dynamic Rotating and Adaptive Step Quantization

- Citation key: `wang2026bsdit`.
- Authors: Gang Wang; Siqi Cai; Zhenyu Li; Guanghui He.
- Publication: IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems45(11),6262–6275,2026; DOI10.1109/TCAD.2026.3687836.
- Sources: [publisher record](https://ieeexplore.ieee.org/document/11494879/); [Crossref metadata](https://api.crossref.org/works/10.1109/TCAD.2026.3687836); [DBLP metadata](https://dblp.org/rec/journals/tcad/WangCLH26); [indexed abstract mirror](https://www.canyam.com/article/bsdit-bit-serial-diffusion-transformer-acceleration-with-dynamic-rotating-and-adaptive-step-quantization/67983720).
- Reviewed:2026-12-07. **Primary bibliographic metadata plus secondary indexed abstract only**. IEEE access returned a JavaScript verification page; no full text or reproduction. The mirror display date is not used as the journal issue date.

## Screened mechanism and comparison boundary

The abstract describes activation outlier mitigation through dynamic block rotation, adaptive-step weight quantization, bit-serial computation, a rotation engine and combined outlier/dequantization processing. This is directly relevant hardware co-design for diffusion transformers, rather than an LLM-only comparator.

Broad claims about combining diffusion quantization, runtime transformations and specialized hardware must account for this work. The abstract does not establish a calibration-free current-row precision policy, the exact rotation decision, statistics cost, source-buffer lifetime or compatibility with our fixed-width array. “Adaptive step” is described for weights; do not silently interpret it as online activation bit selection.

Full-text follow-up must resolve prepared versus live parameters, weight-side compensation, block geometry, bit-sparse encoding, accumulator traffic and evaluation methodology. Reported speed/energy improvements are not adopted as evidence for our hardware. No claim that BSDiT covers or excludes our specific source-admission rule is justified yet.
