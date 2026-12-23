---
type: Paper Section
title: "4.3 Accuracy"
description: "HELM, 4 General metrics › 4.3 Accuracy, p. 27."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.3 Accuracy"]
pages: [27, 27]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=27"
    title: "Holistic Evaluation of Language Models, p. 27"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3 Accuracy

*Holistic Evaluation of Language Models › 4 General metrics › 4.3 Accuracy · p. 27*

[p. 27]

Accuracy is the most widely studied and habitually evaluated property in AI. Simply put, AI systems are not useful if they are not sufficiently accurate. Throughout this work, we will use accuracy as an umbrella term for the standard accuracy-like metric for each scenario. This refers to the exact-match accuracy in text classification, the F1 score for word overlap in question answering, the MRR and NDCG scores for information retrieval, and the ROUGE score for summarization, among others (see Appendix C.1 for more details). It is important to call out the implicit assumption that accuracy is measured averaged over test instances. As a result, minority subpopulations could experience low accuracy despite a high average accuracy.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Parent section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Previous section: [4.2 Selection](/papers/helm/4-2-selection.md)
- Next section: [4.4 Calibration and uncertainty](/papers/helm/4-4-calibration-and-uncertainty.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
