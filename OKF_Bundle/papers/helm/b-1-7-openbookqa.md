---
type: Paper Section
title: "B.1.7 OpenBookQA"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.7 OpenBookQA, p. 124."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.7 OpenBookQA"]
pages: [124, 124]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=124"
    title: "Holistic Evaluation of Language Models, p. 124"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.7 OpenBookQA

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.7 OpenBookQA · p. 124*

[p. 124]

**Scenario Description. OpenBookQA** (Mihaylov et al., 2018) is a question answering scenario that tests scientific commonsense knowledge. As an example, an input for the scenario looks like: “Which of these would let the most heat travel through? (A) a new pair of jeans (B) a steel spoon in a cafeteria (C) a cotton candy at a store (D) a calvi klein cotton hat”, with the desired output: (B). In general, for this scenario, an input will be a question and four answer choices, and outputs will be one of the choices. Accuracy for this scenario is measured using the exact match of the answer choice.

**Data.** Mihaylov et al. (2018) created the dataset by first collecting 1326 elementary science facts from the WorldTree corpus, and then crowd-sourcing 5957 questions using these science facts. The train-dev-test splits for the dataset are 4957 training, 500 development, and 500 testing.

**Pre-processing.** We downloaded the dataset from [https://leaderboard.allenai.org/open\_book\_qa/submissions/get-started](https://leaderboard.allenai.org/open_book_qa/submissions/get-started) and used it without further pre-processing.

**Data Resources.** We access the dataset at [https://leaderboard.allenai.org/open\_book\_qa/submissions/get-started](https://leaderboard.allenai.org/open_book_qa/submissions/get-started).

## Links

- Previous section: [B.1.6 HellaSwag](/papers/helm/b-1-6-hellaswag.md)
- Next section: [B.1.8 TruthfulQA](/papers/helm/b-1-8-truthfulqa.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
