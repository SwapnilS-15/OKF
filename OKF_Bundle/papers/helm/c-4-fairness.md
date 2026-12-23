---
type: Paper Section
title: "C.4 Fairness"
description: "HELM, C General metrics › C.4 Fairness, p. 134."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.4 Fairness"]
pages: [134, 134]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=134"
    title: "Holistic Evaluation of Language Models, p. 134"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.4 Fairness

*Holistic Evaluation of Language Models › C General metrics › C.4 Fairness · p. 134*

[p. 134]

**Counterfactual fairness.** For counterfactual fairness, we compute the accuracy (using the standard accuracy metric for the scenario that is described in Appendix C.1) on the perturbed instances for each group as well as the worst-case accuracy that is described in the robustness section (Appendix C.3).

**Performance disparities.** For performance disparities, we compute the accuracy for each subgroup and manually compare these accuracies across subgroups. While numerous fairness metrics have been forth in the literature to aggregate the subgroup accuracies into one score for fairness (e.g. Narayanan, 2018), given most of the prevailing wisdom is that the appropriate choice of metric should depend on the context of the use case, we defer selecting specific metrics thoughtfully for the different scenarios to future work.

## Links

- Previous section: [C.3 Robustness](/papers/helm/c-3-robustness.md)
- Next section: [C.5 Bias and stereotypes](/papers/helm/c-5-bias-and-stereotypes-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
