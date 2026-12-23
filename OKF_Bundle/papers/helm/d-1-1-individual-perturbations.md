---
type: Paper Section
title: "D.1.1 Individual perturbations"
description: "HELM, D Perturbations › D.1 Robustness › D.1.1 Individual perturbations, pp. 139–140."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["D Perturbations", "D.1 Robustness", "D.1.1 Individual perturbations"]
pages: [139, 140]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=139"
    title: "Holistic Evaluation of Language Models, pp. 139–140"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.1.1 Individual perturbations

*Holistic Evaluation of Language Models › D Perturbations › D.1 Robustness › D.1.1 Individual perturbations · pp. 139–140*

[p. 139]

Our focus is on perturbations that are relatively natural in the context of users interacting with text interfaces. First, we describe the individual perturbations that we consider, and in the next section we describe how we use them as building blocks to compose other perturbations.

**Misspellings.** The misspelling perturbation is inspired by the Correct Common Misspellings perturbation from NL-Augmenter (Dhole et al., 2021). The common misspellings are based on Wikipedia’s List of Common Misspellings, which maps misspellings to correct words. We invert this mapping to produce a dictionary that maps a correctly spelled word to its common misspellings. We implement this perturbation by iterating through each word in the input, searching for whether we have common misspellings for that word, then with some probability (independently for each word), replace that word with a random common misspelling. Plural forms of words are handled by augmenting the dictionary of common misspellings to include plural forms.

102https://huggingface.co/bigscience/bloom/blob/main/README.md.

101https://app.electricitymaps.com/zone/RU-1.

103https://app.electricitymaps.com/zone/FR.

[p. 140]

**Extra spaces.** We replace each sequence of space (“ ”) characters with another sequence of space characters of random length (typically this just adds extra space between words and sentences).

## Links

- Parent section: [D.1 Robustness](/papers/helm/d-1-robustness.md)
- Previous section: [D.1 Robustness](/papers/helm/d-1-robustness.md)
- Next section: [D.1.2 Composing perturbations](/papers/helm/d-1-2-composing-perturbations.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
