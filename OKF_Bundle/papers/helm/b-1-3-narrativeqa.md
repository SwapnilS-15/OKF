---
type: Paper Section
title: "B.1.3 NarrativeQA"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.3 NarrativeQA, p. 122."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.3 NarrativeQA"]
pages: [122, 122]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=122"
    title: "Holistic Evaluation of Language Models, p. 122"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.3 NarrativeQA

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.3 NarrativeQA · p. 122*

[p. 122]

**Scenario Description. NarrativeQA** (Kočisky et al., 2017) is a question answering scenario that features long documents and summaries collected from books and movie scripts. Books were obtained from Project Gutenberg, and movie scripts are scraped from the web. In this work, we focus on the task of question answering using the summaries and we do not use the long documents. Given the summary of a long document, the task is to answer non-localized questions. As an example, an input for the scenario looks like: “Mark Hunter (Slater), a high school student in a sleepy suburb of Phoenix, Arizona, starts an FM pirate radio station that broadcasts from the basement of his parents’ house. Mark is a loner, an outsider, whose only outlet for his teenage angst [omitted for brevity]... Question: Who is Mark Hunter?”, with the desired output: “A loner and outsider student with a radio station.” or “He is a high school student in Phoenix.”. In general, for this scenario, inputs will be summaries of books or movie scripts that are long texts, and outputs will be human-written, short responses to non-localized questions that are not restricted to spans from the documents. Accuracy for this scenario is measured using the F1 score.

**Data.** Kočisky et al. (2017) created the dataset by collecting passages from books and movie scripts, where books were obtained from Project Gutenberg and movie scripts were scraped from the web. The dataset has 1,567 stories (1,102 training, 115 dev, 355 test). Extracted from these stories, the train-dev-test splits for the dataset have 32,747-3,461-10,557 question-answer pairs.

**Pre-processing.** To process the dataset, we download the summaries and question/answer pairs from [https://github.com/deepmind/narrativeqa](https://github.com/deepmind/narrativeqa). Since there are multiple questions per document and testing every question is prohibitively expensive for long-range reasoning tasks, we randomly sample one question per document. No further pre-processing other than tokenization is performed on the dataset.

**Data Resources.** We access the dataset at [https://github.com/deepmind/narrativeqa](https://github.com/deepmind/narrativeqa). The dataset is made available through our benchmark. The dataset has no datasheet available.

## Links

- Previous section: [B.1.2 NewsQA](/papers/helm/b-1-2-newsqa.md)
- Next section: [B.1.4 NaturalQA](/papers/helm/b-1-4-naturalqa.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
