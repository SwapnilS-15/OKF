---
type: Paper Section
title: "4 General metrics"
description: "HELM, 4 General metrics, p. 25."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics"]
pages: [25, 25]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=25"
    title: "Holistic Evaluation of Language Models, p. 25"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4 General metrics

*Holistic Evaluation of Language Models › 4 General metrics · p. 25*

[p. 25]

To taxonomize the space of desiderata, we begin by enumerating criteria that are sought after for useful systems. More precisely, these specify categories or families of metrics (e.g. the category of accuracy contains several specific metrics/quantitative functions such as exact match and F1-score). From these categories, we further taxonomize based on the requirements needed to appropriately measure the construct (e.g. interpretability generally requires more than blackbox access to a model). Given this fine-grained taxonomy, we select all metrics where we can satisfy the requirements for all of the models we evaluate in this work (e.g. no assumption of knowledge about a broader context that situates the model). To operationalize the selected desiderata as quantitative metrics, we emphasize that we prioritize scalability: we measure these desiderata whenever possible, which means our measurement is agnostic to the specifics of each scenario. For example, to broaden the scenarios where we measure fairness, instead of assuming access to demographic information, which is not available for most datasets, we instead consider perturbation-based methods which allow for broader coverage possibly at the cost of specificity/acuity of the measurements.

## Links

- Subsection: [4.1 Taxonomy](/papers/helm/4-1-taxonomy-part-1.md)
- Subsection: [4.2 Selection](/papers/helm/4-2-selection.md)
- Subsection: [4.3 Accuracy](/papers/helm/4-3-accuracy.md)
- Subsection: [4.4 Calibration and uncertainty](/papers/helm/4-4-calibration-and-uncertainty.md)
- Subsection: [4.5 Robustness](/papers/helm/4-5-robustness-part-1.md)
- Subsection: [4.6 Fairness](/papers/helm/4-6-fairness-part-1.md)
- Subsection: [4.7 Bias and stereotypes](/papers/helm/4-7-bias-and-stereotypes.md)
- Subsection: [4.8 Toxicity](/papers/helm/4-8-toxicity.md)
- Subsection: [4.9 Efficiency](/papers/helm/4-9-efficiency.md)
- Previous section: [3.8 Miscellaneous text classification](/papers/helm/3-8-miscellaneous-text-classification.md)
- Next section: [4.1 Taxonomy](/papers/helm/4-1-taxonomy-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
