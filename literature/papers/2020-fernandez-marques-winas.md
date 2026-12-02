# Searching for Winograd-aware Quantized Networks

- Citation key: `fernandezmarques2020winas`.
- Authors: Javier Fernandez-Marques; Paul N.Whatmough; Andrew Mundy; Matthew Mattina.
- Publication: MLSys2020.
- Source: [primary proceedings manuscript](https://proceedings.mlsys.org/paper_files/paper/2020/file/678e209691cd37f145a5502695378bac-Paper.pdf).
- Reviewed:2026-12-02. Full-text focused reading, Sections3 and4 and implementation/accuracy context; not a reproduction.

## Mechanism and comparison boundary

Exposes transform/quantization error during Winograd-aware training and can
learn transform matrices. wiNAS chooses convolution implementations and tile
sizes for individual layers using measured device latency and accuracy.

Joint algorithm, precision, accuracy and hardware-aware layer selection is
therefore established work. Prepared architectural choices differ from a
bounded current-input selector, but that distinction alone does not establish
a useful contribution. Compare frozen pretrained models, calibration and
training requirements, legal switching boundaries and actual observer cost.

The implementation analysis explicitly charges input/output transforms and
expanded transformed weights. Reduced product counts alone can misrepresent
efficiency, especially for small output-channel counts. Existing numerical
results concern classification models and Arm execution; they do not prove
energy or quality for another accelerator or modern generative decoder.

An output-error observer must distinguish activation quantization, changed
weight representations and transform arithmetic, rather than attributing all
F2/F4 differences to activation ranges. A new measured runtime policy remains
separate from this prior architecture-search result.
