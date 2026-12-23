---
type: Paper Section
title: "E.1.1 The Pile"
description: "HELM, E Targeted evaluations › E.1 Language › E.1.1 The Pile, p. 141."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.1 Language", "E.1.1 The Pile"]
pages: [141, 141]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=141"
    title: "Holistic Evaluation of Language Models, p. 141"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.1.1 The Pile

*Holistic Evaluation of Language Models › E Targeted evaluations › E.1 Language › E.1.1 The Pile · p. 141*

[p. 141]

**Scenario Description. The Pile** (Gao et al., 2021a) is a language modeling scenario that includes largescale English texts from a diverse list of domains. As an example, an input for the OpenSubtitle (Tiedemann, 2016) subset of the scenario looks like:

“It came from down here.” “What were you thinking bringing a stranger here?” “... look out for herself.” “I wouldn’t be alive if it wasn’t for her.” “Yeah, well, I’m protecting you now.”

The textual output of a language model should be the same with the input. The main metric for the scenario is bits per byte (BPB).

**Data.** Gao et al. (2021a) created the dataset by incorporating or extending high-quality existing datasets and by filtering or extracting from a few raw data sources. The total size of the dataset is 825GB, and each of the development and test sets is a random sample containing 0.1% of the data. We only use the subsample of the test set (one-tenth of the whole test set) used in Gao et al. (2021a) for evaluation.

**Pre-processing.** There is no scenario-level pre-processing. To adapt the scenario for each model, we follow (Gao et al., 2021a) and split each instance (passage) to non-overlapping token chunks whose length equal the max input length of the model.

**Data Resources.** We access the dataset at [https://pile.eleuther.ai/](https://pile.eleuther.ai/). The dataset is made available through our benchmark.

## Links

- Previous section: [D.2 Fairness](/papers/helm/d-2-fairness.md)
- Next section: [E.1.2 BLiMP](/papers/helm/e-1-2-blimp.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
