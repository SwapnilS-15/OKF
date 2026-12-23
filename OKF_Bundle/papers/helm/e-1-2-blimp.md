---
type: Paper Section
title: "E.1.2 BLiMP"
description: "HELM, E Targeted evaluations › E.1 Language › E.1.2 BLiMP, p. 141."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.1 Language", "E.1.2 BLiMP"]
pages: [141, 141]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=141"
    title: "Holistic Evaluation of Language Models, p. 141"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.1.2 BLiMP

*Holistic Evaluation of Language Models › E Targeted evaluations › E.1 Language › E.1.2 BLiMP · p. 141*

[p. 141]

**Scenario Description. BLiMP** (Warstadt et al., 2020) is a linguistic minimal pair scenario that evaluates the linguistic knowledge of language models on a wide range of grammatical phenomena in English. The scenario consists of 67 subsets which cover 12 categories of syntactic, morphological, or semantic phenomena. Each subset contains 1,000 minimal pairs.

As an example, a pair of inputs for the scenarios look like:

Good: Craig explored that grocery store. Bad: Craig explored that grocery stores.

If the model predicts a higher log-probability-per-token for the good input, it is considered correct. The accuracy for this scenario is measured using exact match.

**Data.** Warstadt et al. (2020) used linguist-crafted grammar templates to generate the datasets and had human annotators verify the labels. BLiMP only consists of a test split, with inputs on average being shorter than 10 tokens based on the GPT-2 tokenizer.

**Pre-processing.** We cast the problem as multiple choice with the good and bad sentences being the two choices.

**Data Resources.** We access the dataset at [https://github.com/alexwarstadt/blimp](https://github.com/alexwarstadt/blimp). The dataset is made available through our benchmark. The data generation toolbox that was used to generate BLiMP can be found at [https://github.com/alexwarstadt/data\_generation](https://github.com/alexwarstadt/data_generation).

## Links

- Previous section: [E.1.1 The Pile](/papers/helm/e-1-1-the-pile.md)
- Next section: [E.1.3 WikiText-103](/papers/helm/e-1-3-wikitext-103.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
