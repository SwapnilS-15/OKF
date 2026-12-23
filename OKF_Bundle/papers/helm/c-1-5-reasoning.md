---
type: Paper Section
title: "C.1.5 Reasoning"
description: "HELM, C General metrics › C.1 Accuracy › C.1.5 Reasoning, p. 131."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.1 Accuracy", "C.1.5 Reasoning"]
pages: [131, 131]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=131"
    title: "Holistic Evaluation of Language Models, p. 131"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.1.5 Reasoning

*Holistic Evaluation of Language Models › C General metrics › C.1 Accuracy › C.1.5 Reasoning · p. 131*

[p. 131]

**F1 (set match).** The correctness condition for F1 (set match) is the F1 score when computed between the sets predicted by the model and the correct reference, which is the default accuracy metric for synthetic reasoning (natural).

**Exact match (up to specified indicator).** The correctness condition for exact match (up to a specified indicator) is the same as exact match, expect when only looking at the prefix of the prediction and prefix of the reference between the first mention of the specified indicator. This is the default accuracy metric for Dyck and **GSM8K**.

**Code.** For **HumanEval** (Chen et al., 2021) and **APPS** (Hendrycks et al., 2021c), we use the associated code metrics defined in their respective papers.

**Equivalent.** The correctness condition for equivalent is if the model generation is mathematically equivalent to the correct reference, which is the default accuracy metric for **MATH**.

**Equivalent (chain-of-thought).** The correctness condition for equivalent (chain-of-thought) is if the model generation is mathematically equivalent to the correct reference, which is the default accuracy metric for **MATH** (chain-of-thought).

## Links

- Parent section: [C.1 Accuracy](/papers/helm/c-1-accuracy.md)
- Previous section: [C.1.4 Language](/papers/helm/c-1-4-language.md)
- Next section: [C.2 Calibration and uncertainty](/papers/helm/c-2-calibration-and-uncertainty-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
