---
name: phd-resume
description: Resume the dissertation research in energy-efficient-inference-phd after a break, branch change or context compaction. Use when reconstructing the active defense question, assessing a proposed step, tracing an earlier conclusion or recording a changed answer across the research repositories.
---

Follow applicable workspace instructions first. Resolve the real path of this
file. Work from the repository containing `.agents/skills/phd-resume`.

1. Run `python3 -B research/navigate.py --resume`. If unavailable, read
   [the plan](../../../research/program/PLAN.md) and its cumulative assessment.
   Reconcile unfinished local work with the public answer. Keep private
   checkpoints local. Flag a conflicting premise before acting on it.
2. Follow the [research protocol](../../../research/program/RESEARCH.md)
   to choose a scientific step. Apply its series gate before admitting a
   continuation. Read the relevant group with `--series` before individual
   evidence. State the question, current limit, proposed
   discriminator and stop condition. Search prior exclusions with
   `python3 -B research/navigate.py --history TERM`. Reopen a case only
   when a changed premise addresses its obstacle.
3. Keep the cumulative defense answer distinct from the latest local result.
   Read one relevant synthesis, then one source if needed. Use
   `--synthesis resources`, `--notes TERM` or `--evidence TERM` with
   the same navigator. Distinguish a proof from a measured example.
   A request for status ends here. This skill grants no execution or
   publication permissions.
   For an explicit dissertation evaluation or a spiral reflection, use
   [phd-assess](../phd-assess/SKILL.md). Ordinary resumption does not require
   a new scorecard. Report scores only in the conversation unless asked to save them.
4. Before writing, follow the [storage protocol](../../../research/program/STORAGE.md).
   Record changed conclusions, limits, evidence and reopening conditions.
   Propagate only affected summaries. Run the owning repository checks.
   Finish with what changed, what remains open and the next decision.
