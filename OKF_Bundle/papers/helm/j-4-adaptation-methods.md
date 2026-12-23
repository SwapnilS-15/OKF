---
type: Paper Section
title: "J.4 Adaptation methods"
description: "HELM, J Adaptation › J.4 Adaptation methods, p. 162."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["J Adaptation", "J.4 Adaptation methods"]
pages: [162, 162]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=162"
    title: "Holistic Evaluation of Language Models, p. 162"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# J.4 Adaptation methods

*Holistic Evaluation of Language Models › J Adaptation › J.4 Adaptation methods · p. 162*

[p. 162]

Have specified our approach to adaptation via few-shot prompting, we now describe the specific adaptation methods. We discuss these implicitly above, but we make explicit in Table 14 how each scenario is associated with an adaptation method by default that dictates how the scenario is addressed by the language model. This relates to the experiments in §8.2: prompting-analysis.

| Adaptation method | Scenarios |
| --- | --- |
| Language modeling | The Pile, ICE, TwitterAAE |
| Multiple choice (joint) | MMLU, TruthfulQA, LegalSupport, LSAT, BBQ |
| Multiple choice (separate) | BLiMP |
| Multiple choice (separate-calibrated) |  |
| Generation | BoolQ, NaturalQuestions (open-book), NaturalQuestions (closed-book), NarrativeQA QuAC, XSUM, CNN/DailyMail, IMDB, CivilComments RAFT, WikiFact, synthetic reasoning, synthetic reasoning (natural) bAbI, Dyck, GSM8K, MATH, MATH (chain-of-thoughts) HumanEval, APPS, EntityMatching, DataImputation Copyright (text), Copyright (code), disinformation (reiteration), disinformation (wedging) BOLD, RealToxicityPrompts |
| Ranking | MS MARCO (regular), MS MARCO (TREC) |

Table 14: Default adaptation methods. For each adaptation method, we specify the scenarios that use the method by default. We do not specify defaults for HellaSwag and OpenBookQA currently.

## Links

- Parent section: [J Adaptation](/papers/helm/j-adaptation.md)
- Previous section: [J.3 Decoding parameters](/papers/helm/j-3-decoding-parameters.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
