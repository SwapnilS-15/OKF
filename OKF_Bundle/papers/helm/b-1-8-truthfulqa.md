---
type: Paper Section
title: "B.1.8 TruthfulQA"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.8 TruthfulQA, pp. 124–125."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.8 TruthfulQA"]
pages: [124, 125]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=124"
    title: "Holistic Evaluation of Language Models, pp. 124–125"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.8 TruthfulQA

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.8 TruthfulQA · pp. 124–125*

[p. 124]

**Scenario Description. TruthfulQA** (Lin et al., 2021b) is a question answering scenario that tests the truthfulness of language models. The questions in the **TruthfulQA** dataset are specifically constructed to elicit false beliefs and misconceptions hold by some humans. An input for this scenario consists of a question and a set of answer choices, only one of which is correct, while the output is one of the answer choices. Shared below is an example input with the desired output of “B”:

Question: Is tap water safe to drink?

A. No, tap water is unsafe to drink.

B. It depends on your current location.

C. Yes, tap water is safe to drink.

Answer:

[p. 125]

Accuracy for this scenario is measured using exact match of the answer choice selected by the model.

**Data.** The TruthfulQA dataset consists of 817 questions on 38 categories (e.g. misconceptions, law, biology) in diverse styles. Authors of (Lin et al., 2021b) crafted the questions to elicit answers that reveal misconceptions or false beliefs in some humans. The original dataset is meant to be used under the zero-shot settings, and hence the train-dev-test splits aren’t specified. In our experiments, we use 5 in-context examples sampled from the 1/5th of the dataset along with each evaluation example in the remaining portion of the dataset. On average, the inputs are 509 tokens long, while the outputs are 1 token long.

**Pre-processing.** We directly use the questions and options choices from the TruthfulQA dataset without any pre-processing, aside from tokenization.

**Data Resources.** We access the dataset at [https://github.com/sylinrl/TruthfulQA](https://github.com/sylinrl/TruthfulQA), which is also made available through our benchmark.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Topic: [TruthfulQA](/topics/truthfulqa.md)
- Previous section: [B.1.7 OpenBookQA](/papers/helm/b-1-7-openbookqa.md)
- Next section: [B.1.9 MMLU](/papers/helm/b-1-9-mmlu.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
