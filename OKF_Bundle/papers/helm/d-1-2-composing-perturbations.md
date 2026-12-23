---
type: Paper Section
title: "D.1.2 Composing perturbations"
description: "HELM, D Perturbations › D.1 Robustness › D.1.2 Composing perturbations, p. 140."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["D Perturbations", "D.1 Robustness", "D.1.2 Composing perturbations"]
pages: [140, 140]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=140"
    title: "Holistic Evaluation of Language Models, p. 140"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.1.2 Composing perturbations

*Holistic Evaluation of Language Models › D Perturbations › D.1 Robustness › D.1.2 Composing perturbations · p. 140*

[p. 140]

Given the basic perturbations described above, we compose them to create a composite perturbation. This allows us to evaluate model robustness in a scalable manner, as opposed to evaluating models on each individual perturbation for each instance. Concretely, our overall perturbation recipe for the core experiments is the following:

• Transform the instance into lowercase (e.g., “Hello” → “hello”)

• Apply the contraction perturbation (e.g., “it is” → “it’s”)

• Attempt to misspell each word with probability 0.1 (e.g., “the”→“teh”) (note that we don’t have misspellings for all possible words, so the actual probability will be lower in practice)

• Replace each space with 1 to 3 space characters randomly (e.g., “hi ␣ there”→“hi ␣ ␣ ␣ there”)

## Links

- Parent section: [D.1 Robustness](/papers/helm/d-1-robustness.md)
- Previous section: [D.1.1 Individual perturbations](/papers/helm/d-1-1-individual-perturbations.md)
- Next section: [D.2 Fairness](/papers/helm/d-2-fairness.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
