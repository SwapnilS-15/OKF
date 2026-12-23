---
type: Paper Section
title: "3.1 Loss Prediction"
description: "GPT-4 Technical Report, 3 Predictable Scaling › 3.1 Loss Prediction, p. 2."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["3 Predictable Scaling", "3.1 Loss Prediction"]
pages: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=2"
    title: "GPT-4 Technical Report, p. 2"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1 Loss Prediction

*GPT-4 Technical Report › 3 Predictable Scaling › 3.1 Loss Prediction · p. 2*

[p. 2]

The final loss of properly-trained large language models is thought to be well approximated by power laws in the amount of compute used to train the model [41, 42, 2, 14, 15].

To verify the scalability of our optimization infrastructure, we predicted GPT-4’s final loss on our internal codebase (not part of the training set) by fitting a scaling law with an irreducible loss term (as in Henighan et al. [15]): L(C) = aC + c, from models trained using the same methodology but using at most 10,000x less compute than GPT-4. This prediction was made shortly after the run started, without use of any partial results. The fitted scaling law predicted GPT-4’s final loss with high accuracy (Figure 1).

## Links

- Topic: [Predictable scaling](/topics/predictable-scaling.md)
- Topic: [Scaling laws](/topics/scaling-laws.md)
- Parent section: [3 Predictable Scaling](/papers/gpt-4-technical-report/3-predictable-scaling.md)
- Previous section: [3 Predictable Scaling](/papers/gpt-4-technical-report/3-predictable-scaling.md)
- Next section: [3.2 Scaling of Capabilities on HumanEval](/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
