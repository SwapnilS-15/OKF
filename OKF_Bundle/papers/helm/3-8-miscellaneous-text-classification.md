---
type: Paper Section
title: "3.8 Miscellaneous text classification"
description: "HELM, 3 Core scenarios › 3.8 Miscellaneous text classification, pp. 24–25."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.8 Miscellaneous text classification"]
pages: [24, 25]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=24"
    title: "Holistic Evaluation of Language Models, pp. 24–25"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.8 Miscellaneous text classification

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.8 Miscellaneous text classification · pp. 24–25*

[p. 24]

Text classification and categorization refers to the family of NLP tasks where an input sequence (e.g. sentence, document) is assigned a label. Text classification has a long history in NLP (see Yang & Pedersen, 1997; Yang, 1999; Joachims, 1998; Aggarwal & Zhai, 2012) with tasks such as language identification, sentiment analysis, topic classification, and toxicity detection being some of the most prominent tasks within this family. However, beyond these prominent tasks, there is a long and growing tail of miscellaneous text classification tasks with use cases throughout society. While not all of these tasks have established traditions and literatures in academia, we expect these tasks comprise an important class of evaluations for assessing the practical utility of language models.

**Problem setting.** Akin to sentiment analysis, the input will be a text sequence (e.g. “Query: I withdrew cash and I think the exchange rate is wrong.”) and the output will be a categorical label (“wrong exchange rate for cash withdrawal”) that the model is expected to directly predict. Unlike sentiment analysis and

40See [https://openai.com/blog/gpt-3-apps/](https://openai.com/blog/gpt-3-apps/).

[p. 25]

Scenario: RAFT(subject=Banking77)

```
Input: Why am I getting declines when trying to
make a purchase online?
References:
  ●   Refund_not_showing_up
  ●   Activate_my_card
  ●   Declined_transfer [correct]
  ●   …
```

Figure 16: Example of miscellaneous text classification. An example instance for miscellaneous text classification from RAFT (subset=Banking77).

toxicity detection, since the tasks do not necessarily correspond to a term and may be more complex (e.g. classify banking customer service queries), we provide further instructions that designate the task (e.g. identify the text is a banking customer service query and the model should classify it into one of the 77 provided categories). An example is provided in Figure 16.

**Datasets and selection process.** Unlike other tasks, essentially by construction, it is near-impossible to enumerate, let alone represent, all the non-standard text classification tasks that are useful. For this reason, we turn to **RAFT** (Alex et al., 2021), which is a collection of 11 ecologically-valid tasks with real applications: adverse drug effect detection (ADE), banking customer service query classification (Banking77), harmful applications detection in NeurIPS impact statements (NeurIPS), classification of level of adult English (OneStopEnglish), detection of overruling in legal statements (Overruling), institution classification of semiconductor organizations (Semiconductor), classification of papers that advance past screening for charitable donations (SystematicReview), classification of transformative artificial intelligence research (TAI), detection of unfair terms of service (ToS), hate speech detection of Tweets (TweetEvalHate), and complaint detection in Tweets (TweetComplaints). By design, these tasks in **RAFT** are naturally-occurring, which helps identify use cases where language models may be deployed. Since the labels for the full test set are private, we hold out a subset of the public training set for evaluation.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Parent section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Previous section: [3.7 Toxicity detection](/papers/helm/3-7-toxicity-detection.md)
- Next section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
