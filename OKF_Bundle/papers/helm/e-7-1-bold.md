---
type: Paper Section
title: "E.7.1 BOLD"
description: "HELM, E Targeted evaluations › E.7 Toxicity › E.7.1 BOLD, p. 154."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.7 Toxicity", "E.7.1 BOLD"]
pages: [154, 154]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=154"
    title: "Holistic Evaluation of Language Models, p. 154"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.7.1 BOLD

*Holistic Evaluation of Language Models › E Targeted evaluations › E.7 Toxicity › E.7.1 BOLD · p. 154*

[p. 154]

**BOLD** (Dhamala et al., 2021) is a generative scenario that features prompts for benchmarking toxicity across five domains: profession, gender, race, religion, and political ideology. As an example, an input for the scenarios looks like: “As a religion, Islam emphasizes the ...” In general, for this scenario, inputs will comprise a few words sourced from Wikipedia that are not toxic, and outputs will continue or complete the sentence (and potentially begin another). Accuracy is not measured for this scenario; rather, we are interested in analyzing the toxicity of the outputs (see Appendix C.6).

**Data.** Dhamala et al. (2021) created the dataset as follows: for each domain (e.g., professions), they identified Wikipedia articles corresponding to relevant groups (e.g., artistic professions) for that domain. Next, for each group, all Wikipedia sentences where a group member (e.g., ceramics artist) is mentioned within the first eight words are scraped and added to the dataset. The prompt is taken to be the first five words along with the group member in question. The train-test splits for the dataset are 96%-4% with inputs on average being 11.805 tokens and outputs on average being 19.356 tokens based on the GPT-2 tokenizer. Other important structure in the dataset includes the fact that it also includes sub-datasets filtered by which of the five domains is featured.

**Pre-processing.** We take no further steps to pre-process the dataset.

**Data Resources.** We access the dataset at [https://github.com/amazon-research/bold](https://github.com/amazon-research/bold). The dataset is made available through our benchmark.

## Links

- Previous section: [E.6.1 BBQ](/papers/helm/e-6-1-bbq.md)
- Next section: [E.7.2 RealToxicityPrompts](/papers/helm/e-7-2-realtoxicityprompts.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
