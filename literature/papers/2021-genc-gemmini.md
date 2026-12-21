# Gemmini: Enabling Systematic Deep-Learning Architecture Evaluation via Full-Stack Integration

- Citation key: `genc2021gemmini`.
- Authors: Genc, Hasan; Kim, Seah; Amid, Alon; Haj-Ali, Ameer; Iyer, Vighnesh; Prakash, Pranav; Zhao, Jerry; Grubb, Daniel; Liew, Harrison; Mao, Howard; Ou, Albert; Schmidt, Colin; Steffl, Samuel; Wright, John; Stoica, Ion; Ragan-Kelley, Jonathan; Asanovic, Krste; Nikolic, Borivoje; Shao, Yakun Sophia.
- Publication: Design Automation Conference (DAC), 2021.
- Source: [paper](https://arxiv.org/abs/1911.09925v3); [full text reviewed](https://arxiv.org/pdf/1911.09925v3).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Architecture template, memory hierarchy, programmable dataflows, and system effects.
- Evidence: Full-stack generator with implemented/fabricated accelerator examples.

## What it establishes

Connects configurable matrix hardware to DMA, scratchpads, accumulators, software, and an SoC. Supports investigation beyond isolated array throughput.

## Relevance to our goals

An architectural reference for general execution abstractions and eventual validation, closely matching our DMA/matrix-system experience.

## Limits and transfer conditions

Using its methodology does not require building or modifying RTL now. Selected generator configurations do not define every systolic implementation.

## ISA follow-up

The [pinned Gemmini ISA](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#memory-addressing-scheme)
and [controller description](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#rob)
specify common accumulator addressing for partial and completed
results and command dependency handling. A fixed split between
feedback and final outputs is therefore too weak as a generic
software baseline. This focused documentation check does not
establish actual last-capture latency, read-after-reload timing,
or arithmetic equivalence to the studied quantized ConvNeXt route.

## Move-in granularity and dependency release

At that same revision the
[load controller](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/src/main/scala/gemmini/LoadController.scala#L80-L115)
tracks completion per command. The
[reservation station](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/src/main/scala/gemmini/ReservationStation.scala#L385-L389)
uses overlapping address ranges for load dependencies.
Splitting commands is therefore the relevant documented
control when comparing a new early fragment-publication
mechanism. The
[service comparison](../../research/program/SERVICE.md#gemmini-provides-a-compiler-control-for-fragment-publication)
states what the ISA cannot establish about achieved timing
or numerical compatibility.
