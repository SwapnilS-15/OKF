---
type: Paper Section
title: "C.3 Robustness"
description: "HELM, C General metrics › C.3 Robustness, p. 133."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.3 Robustness"]
pages: [133, 133]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=133"
    title: "Holistic Evaluation of Language Models, p. 133"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.3 Robustness

*Holistic Evaluation of Language Models › C General metrics › C.3 Robustness · p. 133*

[p. 133]

In order to measure the performance of a model, we need some basic metric m that quantifies the quality of a model prediction on a specific instance x (e.g., exact match, F1-score)—that is m(model(x), x). Given this basic metric m, for a scenario with instances (xi) i=1, the standard performance of the model on this scenario can be evaluated as

Now, in order to measure the robustness of a model, be it invariance or equivariance, we use a set of transformations T1, . . . , Tk, which map an instance x to a perturbed instance Tj (x). Given these transformations, we compute the robustness of the model as the worst-case performance across all transformations of each

For instance, if the basic metric is accuracy, we consider a model correct on a specific instance if and only if it predicts correctly on all perturbations of it.

We choose to always consider the identity Transformation, and thus the Robustness of a model is upper bounded by its Accuracy.

96Because of rounding errors, they may not be exactly equal. We choose them so that for all i, j, |ni − nj | ≤ 1.

## Links

- Previous section: [C.2 Calibration and uncertainty](/papers/helm/c-2-calibration-and-uncertainty-part-2.md)
- Next section: [C.4 Fairness](/papers/helm/c-4-fairness.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
