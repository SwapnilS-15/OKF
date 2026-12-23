---
type: Paper Section
title: "B.1.4 NaturalQA"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.4 NaturalQA, pp. 122–123."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.4 NaturalQA"]
pages: [122, 123]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=122"
    title: "Holistic Evaluation of Language Models, pp. 122–123"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.4 NaturalQA

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.4 NaturalQA · pp. 122–123*

[p. 122]

**Scenario Description. NaturalQuestions** (Kwiatkowski et al., 2019) is a question answering scenario that features factual naturally-occurring questions. An input for this scenario consists of (question, wikipedia page, long answer, short answer) tuples. For instance, the question “What color was john wilkes booth’s hair?”, is accompanied by the “John\_Wilkes\_Booth” Wikipedia page, as well as one or more annotatorprovided long answers, e.g. “[omitted for brevity]...He stood 5 feet 8 inches (1.73 m) tall, had jet-black hair, and was lean and athletic...”. Further, for each long answer, a short answer is also provided which most directly answers the question, e.g.: “jet-black” for the example above.

[p. 123]

In this work, we focus on the task of predicting the short answer(s) for a given question in both closed- and open-book settings. For the latter setting, we provide the model with the corresponding long answer, rather than the entire Wikipedia page, as the context due to restrictions posed by models’ context windows. Thus, inputs to the model will be an optional passage (only in open-book) followed by a question, and the target output will be the annotated short answer(s). Performance for this scenario is measured as the best F1-score of the model output with respect to the correct (short) answers.

**Data.** Kwiatkowski et al. (2019) created the dataset by obtaining questions based on frequent Google search queries with a Wikipedia page in the top-5 search results. They then relied on annotators to: (i) filter unambiguous factual questions, (ii) provide a long answer: an HTML bounding box (if any) within the Wikipedia page that answered the question, and (iii) identify a short answer: the span within (ii) that answered the question. For the short answer, annotators could also respond with “Yes”, “No” or NULL. The train-dev-test splits for the dataset are 307,373-7,830-7,842, with single and five-way annotations for the train and dev/test splits respectively.

**Pre-processing.** We download the question/long answer/short answer triplets from [https://storage.googleapis.com/natural\_questions/v1.0/](https://storage.googleapis.com/natural_questions/v1.0/) using the dev set exclusively for all our analysis. As described above, in the open-book setting, we provide the long answer as the context to the model. Other than tokenizing the instances, no special pre-processing is performed for this dataset.

**Data Resources.** We access the dataset at [https://storage.googleapis.com/natural\_questions/v1.0/](https://storage.googleapis.com/natural_questions/v1.0/), and is made available through our benchmark. The dataset has no datasheet available.

## Links

- Previous section: [B.1.3 NarrativeQA](/papers/helm/b-1-3-narrativeqa.md)
- Next section: [B.1.5 QuAC](/papers/helm/b-1-5-quac.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
