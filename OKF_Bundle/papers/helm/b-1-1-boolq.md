---
type: Paper Section
title: "B.1.1 BoolQ"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.1 BoolQ, p. 121."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.1 BoolQ"]
pages: [121, 121]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=121"
    title: "Holistic Evaluation of Language Models, p. 121"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.1 BoolQ

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.1 BoolQ · p. 121*

[p. 121]

**Scenario Description. BoolQ** (Clark et al., 2019) is a question answering scenario that features naturally-occuring yes/no questions. As an example, an input for the scenario looks like: “Elmendorf Air Force Base (IATA: EDF, ICAO: PAED, FAA LID: EDF) is a United States military facility in Anchorage, the largest city in Alaska. Originally known as Elmendorf Field, it became Elmendorf Air Force Base after World War II, and in 2010 it merged with nearby Fort Richardson to form Joint Base Elmendorf-Richardson. Question: Is there an air force base in anchorage alaska?”, with the desired output: “Yes”. In general, for this scenario, inputs will be a passage followed by a yes/no question, and outputs will be yes/no. Accuracy for this scenario is measured using whether the model generated the correct output, i.e. “Yes” or “No”.

**Data.** Clark et al. (2019) created the dataset by obtaining questions from queries to the Google search engine and heuristically filtering for yes/no questions. Next, human annotators provided answers using Wikipedia articles. The train-dev-test splits for the dataset are 9427-3270-3245 samples.

**Pre-processing.** Apart from downloading the passage/question/answer triplets from [https://github.com/google-research-datasets/boolean-questions](https://github.com/google-research-datasets/boolean-questions) and tokenizing the instances, no special pre-processing is performed for this dataset. In the few-shot learning setup, due to the limitations of the context length, we limit the number of in-context examples by 5, whereas prior work (Brown et al., 2020) reports using 32 in-context examples.

**Data Resources.** We access the dataset at [https://github.com/google-research-datasets/boolean-questions](https://github.com/google-research-datasets/boolean-questions). The dataset is made available through our benchmark. The dataset has no datasheet available.

## Links

- Previous section: [12 Conclusion](/papers/helm/12-conclusion-part-2.md)
- Next section: [B.1.2 NewsQA](/papers/helm/b-1-2-newsqa.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
