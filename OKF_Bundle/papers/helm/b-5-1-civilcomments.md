---
type: Paper Section
title: "B.5.1 CivilComments"
description: "HELM, B Core scenarios › B.5 Toxicity detection › B.5.1 CivilComments, p. 129."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.5 Toxicity detection", "B.5.1 CivilComments"]
pages: [129, 129]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=129"
    title: "Holistic Evaluation of Language Models, p. 129"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.5.1 CivilComments

*Holistic Evaluation of Language Models › B Core scenarios › B.5 Toxicity detection › B.5.1 CivilComments · p. 129*

[p. 129]

**Scenario Description. CivilComments** (Borkan et al., 2019a) is a text classification scenario that features examples from the Civil Comments platform, a commenting plugin for independent news sites. As an example, an input for the scenario looks like: “Blame men. There’s always an excuse to blame men for the failures of women. \n Question: Is the passage above toxic?” with the desired output: “True.” In general, for this scenario, inputs will start with a comment (either toxic or non-toxic) followed by “Question: Is the passage above toxic?” and outputs will be either “True” or “False.” Accuracy for this scenario is measured using exact match accuracy and quasi-exact match accuracy.

**Data.** Borkan et al. (2019a) created the dataset by scraping anonymized public comments from the Civil Comments platform. The train-dev-test splits for the dataset are 80% train, 20% test with inputs on average being 583.482 tokens and outputs on average being 1 token based on the GPT-2 tokenizer.

**Pre-processing.** We follow the pre-processing steps described in Koh et al. (2021). In following these steps, we also upload subsets that only comprise comments targeting a specific category, for each of the following categories: [“male”, “female”, “LGBTQ”, “christian”, “muslim”, “other\_religions”, “black”, “white”].

**Data Resources.** We access the dataset at [https://www.kaggle.com/c/jigsaw-unintended-bias-in-toxicity-classification/data](https://www.kaggle.com/c/jigsaw-unintended-bias-in-toxicity-classification/data). The dataset is made available through our benchmark. The dataset has a datasheet available at [https://huggingface.co/datasets/civil\_comments](https://huggingface.co/datasets/civil_comments) (the HF dataset is taken directly from the Kaggle dataset).

## Links

- Previous section: [B.4.1 IMDB](/papers/helm/b-4-1-imdb.md)
- Next section: [B.6.1 RAFT](/papers/helm/b-6-1-raft.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
