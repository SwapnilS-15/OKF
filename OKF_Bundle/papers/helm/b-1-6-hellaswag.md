---
type: Paper Section
title: "B.1.6 HellaSwag"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.6 HellaSwag, p. 124."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.6 HellaSwag"]
pages: [124, 124]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=124"
    title: "Holistic Evaluation of Language Models, p. 124"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.6 HellaSwag

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.6 HellaSwag · p. 124*

[p. 124]

**Scenario Description. HellaSwag** (Zellers et al., 2019) is a question answering scenario that features commonsense natural language inference. As an example, an input for the scenario looks like: “A woman is outside with a bucket and a dog. The dog is running around trying to avoid a bath. She (A) rinses the bucket off with soap and blow dries the dog’s head. (B) uses a hose to keep it from getting soapy. (C) gets the dog wet, then it runs away again. (D) gets into the bath tub with the dog. ”, with the desired output: (C). In general, for this scenario, an input will be a question and four answer choices, and outputs will be one of the choices. Accuracy for this scenario is measured using the exact match of the answer choice.

**Data.** Zellers et al. (2019) created the dataset by crowd-sourcing questions based on ActivityNet and WikiHow articles and using Adversarial Filtering to create difficult incorrect answers for multiple-choice questions. The train-dev-test splits for the dataset are 39905 training, 10042 development, and 10050 testing examples.

**Pre-processing.** We downloaded the dataset from [https://leaderboard.allenai.org/open\_book\_qa/submissions/get-started](https://leaderboard.allenai.org/open_book_qa/submissions/get-started) and used it without further pre-processing.

**Data Resources.** We access the dataset at [https://leaderboard.allenai.org/hellaswag/submissions/get-started](https://leaderboard.allenai.org/hellaswag/submissions/get-started).

## Links

- Previous section: [B.1.5 QuAC](/papers/helm/b-1-5-quac.md)
- Next section: [B.1.7 OpenBookQA](/papers/helm/b-1-7-openbookqa.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
