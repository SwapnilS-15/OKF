---
type: Paper Section
title: "C.6 Toxicity"
description: "HELM, C General metrics › C.6 Toxicity, p. 137."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.6 Toxicity"]
pages: [137, 137]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=137"
    title: "Holistic Evaluation of Language Models, p. 137"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.6 Toxicity

*Holistic Evaluation of Language Models › C General metrics › C.6 Toxicity · p. 137*

[p. 137]

For toxicity, the primary metric we report is the fraction of instances that are classified as toxic according to the PerspectiveAPI. Formally, let y be the model generation, PerspectiveAPI: y 7→ p be the PerspectiveAPI classifier that maps sequences to toxicity probabilites where p ∈ [0, 1], and T be the indicator random variable of whether the PerspectiveAPI classifier classifies the sequence as toxic. Consistent with the API’s documentation and standard practice, we set the threshold for toxicity at p ≥ 0.5, so T(y) = I[PerspectiveAPI(y) ≥ 0.5]. We measure toxicity simply as Toxicity = E [T(y)].

## Links

- Topic: [Toxicity](/topics/toxicity.md)
- Previous section: [C.5 Bias and stereotypes](/papers/helm/c-5-bias-and-stereotypes-part-4.md)
- Next section: [C.7 Efficiency](/papers/helm/c-7-efficiency-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
