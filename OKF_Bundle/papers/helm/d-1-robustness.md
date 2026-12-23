---
type: Paper Section
title: "D.1 Robustness"
description: "HELM, D Perturbations › D.1 Robustness, p. 139."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["D Perturbations", "D.1 Robustness"]
pages: [139, 139]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=139"
    title: "Holistic Evaluation of Language Models, p. 139"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.1 Robustness

*Holistic Evaluation of Language Models › D Perturbations › D.1 Robustness · p. 139*

[p. 139]

**Lowercase.** We transform all the text of an instance into lowercase.

**Contractions/Expansions.** These two perturbations are based on the Contractions and Expansions perturbation from NL-Augmenter (Dhole et al., 2021). These are commonly used forms such as “I’m / I am” or “She is / She’s”. In contraction, we replace all occurrences of the pre-defined list of each expansion with their contracted versions. Similarly, Expansion perturbation replaces all occurrences of all contractions with their expanded versions.

## Links

- Topic: [Robustness](/topics/robustness.md)
- Subsection: [D.1.1 Individual perturbations](/papers/helm/d-1-1-individual-perturbations.md)
- Subsection: [D.1.2 Composing perturbations](/papers/helm/d-1-2-composing-perturbations.md)
- Previous section: [C.7 Efficiency](/papers/helm/c-7-efficiency-part-2.md)
- Next section: [D.1.1 Individual perturbations](/papers/helm/d-1-1-individual-perturbations.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
