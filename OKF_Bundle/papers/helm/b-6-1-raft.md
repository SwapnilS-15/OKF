---
type: Paper Section
title: "B.6.1 RAFT"
description: "HELM, B Core scenarios › B.6 Miscellaneous text classification › B.6.1 RAFT, pp. 129–130."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.6 Miscellaneous text classification", "B.6.1 RAFT"]
pages: [129, 130]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=129"
    title: "Holistic Evaluation of Language Models, pp. 129–130"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.6.1 RAFT

*Holistic Evaluation of Language Models › B Core scenarios › B.6 Miscellaneous text classification › B.6.1 RAFT · pp. 129–130*

[p. 129]

**Scenario Description. RAFT** (Alex et al., 2021) is a text classification scenario that features tasks naturally occurring in real-world settings. As an example, an input for the scenario looks like: “ In law, an overruling sentence is a statement that nullifies a previous case decision as a precedent, by a constitutionally valid statute or a decision by the same or higher ranking court which establishes a different rule on the point of law involved. Label the sentence based on whether it is overruling or not. Possible labels: 1. not overruling 2. overruling Sentence: consequently, it is overthrow. ”, with the desired output: “overruling.” In general, for this scenario, inputs will include a task-specific instruction followed by the target example to classify, and outputs will be one of the classes provided in the instructions. Accuracy for this scenario is measured using exact match.

[p. 130]

**Data.** Alex et al. (2021) created the dataset by curating from 11 real-world datasets. The train-dev-test splits for the dataset are 550 training and 28712 development examples. Since the true test set is hidden, we report results on the development split.

**Pre-processing.** To process the dataset, we extract the task-specific instructions from the original examples provided by Alex et al. (2021) at [https://github.com/oughtinc/raft-baselines/tree/master/example\_prompts](https://github.com/oughtinc/raft-baselines/tree/master/example_prompts).

**Data Resources.** We access the dataset at [https://huggingface.co/datasets/ought/raft](https://huggingface.co/datasets/ought/raft). The dataset is made available through our benchmark. The dataset has a datasheet available at [https://huggingface.co/datasets/ought/raft](https://huggingface.co/datasets/ought/raft).

## Links

- Previous section: [B.5.1 CivilComments](/papers/helm/b-5-1-civilcomments.md)
- Next section: [C.1 Accuracy](/papers/helm/c-1-accuracy.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
