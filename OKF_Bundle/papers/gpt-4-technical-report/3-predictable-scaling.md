---
type: Paper Section
title: "3 Predictable Scaling"
description: "GPT-4 Technical Report, 3 Predictable Scaling, p. 2."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["3 Predictable Scaling"]
pages: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=2"
    title: "GPT-4 Technical Report, p. 2"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3 Predictable Scaling

*GPT-4 Technical Report › 3 Predictable Scaling · p. 2*

[p. 2]

A large focus of the GPT-4 project was building a deep learning stack that scales predictably. The primary reason is that for very large training runs like GPT-4, it is not feasible to do extensive model-specific tuning. To address this, we developed infrastructure and optimization methods that have very predictable behavior across multiple scales. These improvements allowed us to reliably predict some aspects of the performance of GPT-4 from smaller models trained using 1, 000× – 10, 000× less compute.

## Links

- Topic: [GPT-4](/topics/gpt-4.md)
- Topic: [Predictable scaling](/topics/predictable-scaling.md)
- Subsection: [3.1 Loss Prediction](/papers/gpt-4-technical-report/3-1-loss-prediction.md)
- Subsection: [3.2 Scaling of Capabilities on HumanEval](/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md)
- Previous section: [2 Scope and Limitations of this Technical Report](/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md)
- Next section: [3.1 Loss Prediction](/papers/gpt-4-technical-report/3-1-loss-prediction.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
