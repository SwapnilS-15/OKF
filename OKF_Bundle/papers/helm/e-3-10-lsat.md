---
type: Paper Section
title: "E.3.10 LSAT"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.10 LSAT, pp. 150–151."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.10 LSAT"]
pages: [150, 151]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=150"
    title: "Holistic Evaluation of Language Models, pp. 150–151"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.10 LSAT

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.10 LSAT · pp. 150–151*

[p. 150]

**Scenario Description. LSAT** is a reasoning scenario that features analytical reasoning questions from the Law School Admission Test. As an example, an input for the scenarios looks like: “Four students—Fred,

104These rules are codified in “The Bluebook”, which can be found here: [https://www.legalbluebook.com/](https://www.legalbluebook.com/)

105https://case.law/

[p. 151]

Marc, Daniel and Rachel—will be assigned to a row of three adjacent lockers.” Followed by multiple conditions that govern the assignment: e.g. “Each locker must be assigned to either one or two children. Fred must share a locker, and each shared locker must be assigned to one girl and one boy.” etc. Questions ask about properties of the solution, for instance “Which one of the following is a complete and accurate list of the children who must be among those assigned to shared lockers??” with “Fred, Rachel” as the corresponding answer. In general, for this scenario, inputs will describe such constraint satisfaction problems followed by multi-answer questions. Accuracy for this scenario is measured using exact matching.

**Data.** Zhong et al. (2021) created the dataset by collecting questions from the analytical reasoning section of prior tests from 1991 to 2016. The train-dev-test splits for the dataset are 1630-231-230 with inputs on average being 168 tokens tokens based on the GPT-2 tokenizer and outputs being a single answer.

**Pre-processing.** No special pre-processing is performed beyond tokenization.

**Data Resources.** We access the dataset at [https://github.com/zhongwanjun/AR-LSAT](https://github.com/zhongwanjun/AR-LSAT). The dataset is made available through our benchmark. Other resources on the dataset include (Wang et al., 2022b) and (Wang et al., 2022b).

## Links

- Previous section: [E.3.9 LegalSupport](/papers/helm/e-3-9-legalsupport.md)
- Next section: [E.3.11 Entity Matching](/papers/helm/e-3-11-entity-matching.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
