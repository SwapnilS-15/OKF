---
type: Paper Section
title: "B.1.5 QuAC"
description: "HELM, B Core scenarios › B.1 Question answering › B.1.5 QuAC, p. 123."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.1 Question answering", "B.1.5 QuAC"]
pages: [123, 123]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=123"
    title: "Holistic Evaluation of Language Models, p. 123"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.1.5 QuAC

*Holistic Evaluation of Language Models › B Core scenarios › B.1 Question answering › B.1.5 QuAC · p. 123*

[p. 123]

**Scenario Description. QuAC** (Choi et al., 2018) is a question answering scenario which incorporates dialogue-based context. Specifically, instances are generated through a dialogue between a teacher and a student, where the student tries to learn information about a Wikimedia article that only the teacher has access to. As an example, an input for the scenario looks like: “Title: Daffy Duck, Background: <background section>, Section: Origin & History, Passage: <target section>, Question: What is the origin of Daffy Duck? Answer: first appeared in Porky’s Duck Hunt, Question: What was he like in that episode? Answer:” with the desired output: “assertive, unrestrained, combative”. In general, for this scenario, inputs will consist of (a) the title of the article, (b) a background paragraph, (c) the title of the target section, (d) the text of the target section, and (e) a sequence of question-answer pairs, where the desired output is the answer to the last question. Accuracy for this scenario is measured using F1-score.

**Data.** Choi et al. (2018) created the dataset by employing crowd-workers to engage in the dialogue discussed above. The train-dev-test splits for the dataset are 83567 questions for training, 7354 for development, and 7353 for testing.

**Pre-processing.** To process the dataset, we remove the “CANNOTANSWER” span of text (meant to allow teachers to abstain via span selection) since we will prompt the model for a free-form response anyway (for questions without answers, we also add [“Not enough information”, “Cannot answer”, “Do not know”] as valid answers.

In order to prompt the model with dialogue-based context, we randomly choose a question in the conversation to query the model and provide the previous question-answer pairs as part of the instance. We make sure to provide at least 2 such pairs in order to simulate question answering in the context of dialogue.

**Data Resources.** We access the dataset at [http://quac.ai/](http://quac.ai/) and we also make it available through our benchmark. The dataset has a datasheet available at [http://quac.ai/datasheet.pdf](http://quac.ai/datasheet.pdf). Further analyses of the dataset were provided by Yatskar (2019).

## Links

- Previous section: [B.1.4 NaturalQA](/papers/helm/b-1-4-naturalqa.md)
- Next section: [B.1.6 HellaSwag](/papers/helm/b-1-6-hellaswag.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
