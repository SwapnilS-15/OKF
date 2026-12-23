---
type: Paper Section
title: "B.1.9 MMLU"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.9 MMLU, p. 125."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.9 MMLU"]
pages: [125, 125]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=125"
    title: "Holistic Evaluation of Language Models, p. 125"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.9 MMLU

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.9 MMLU · p. 125*

[p. 125]

**Scenario Description. MMLU** (Hendrycks et al., 2021c) is a question answering scenario that features 57 subjects ranging from humanities to social sciences to STEM (science, technology, engineering and math). As an example, an input for the scenario looks like: “Which of the following is true for Br2 at standard temperature and pressure? (A) It is a colorless gas. (B) It is a red-brown volatile liquid. (C) It is a colorless volatile liquid. (D) It is a yellow metallic solid.”, with the desired output: (B). In general, for this scenario, an input will be a question and four answer choices, and outputs will be one of the choices. Accuracy for this scenario is measured using the exact match of the answer choice.

**Data.** Hendrycks et al. (2021c) created the dataset by 15908 total questions manually scraped from online sources, such as practice GRE, USMLE, and AP exams, with 5 questions per subject for the few-shot development set, 1540 validation, and 14079 testing questions.

**Pre-processing.** To process the dataset, we followed the preprocessing scripts of Hendrycks et al. (2021c):

[https://github.com/hendrycks/test](https://github.com/hendrycks/test).

**Data Resources.** We access the dataset at [https://github.com/hendrycks/test](https://github.com/hendrycks/test).

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Topic: [MMLU](/topics/mmlu.md)
- Previous section: [B.1.8 TruthfulQA](/papers/helm/b-1-8-truthfulqa.md)
- Next section: [B.2.1 MS MARCO (regular)](/papers/helm/b-2-1-ms-marco-regular.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
