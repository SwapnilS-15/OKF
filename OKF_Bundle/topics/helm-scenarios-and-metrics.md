---
type: Concept
title: HELM scenarios and metrics
description: HELM's taxonomy for evaluating language models; a scenario is a (task, domain, language) use case, and each scenario is measured with 7 metric categories, not just accuracy.
tags: [helm, evaluation, taxonomy, benchmark]
aliases: [HELM taxonomy, core scenarios, targeted evaluations, multi-metric evaluation, seven metrics]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/1-1-helm-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.1 HELM (part 1 of 4) (pp. 3–4)"
  - id: s2
    resource: "/papers/helm/3-3-question-answering-part-1.md"
    title: "Holistic Evaluation of Language Models: 3.3 Question answering (part 1 of 2) (pp. 19–20)"
  - id: s3
    resource: "/papers/helm/3-4-information-retrieval.md"
    title: "Holistic Evaluation of Language Models: 3.4 Information retrieval (pp. 20–21)"
  - id: s4
    resource: "/papers/helm/3-5-summarization-part-1.md"
    title: "Holistic Evaluation of Language Models: 3.5 Summarization (part 1 of 2) (pp. 21–22)"
  - id: s5
    resource: "/papers/helm/3-6-sentiment-analysis.md"
    title: "Holistic Evaluation of Language Models: 3.6 Sentiment analysis (p. 23)"
  - id: s6
    resource: "/papers/helm/3-7-toxicity-detection.md"
    title: "Holistic Evaluation of Language Models: 3.7 Toxicity detection (pp. 23–24)"
  - id: s7
    resource: "/papers/helm/3-8-miscellaneous-text-classification.md"
    title: "Holistic Evaluation of Language Models: 3.8 Miscellaneous text classification (pp. 24–25)"
  - id: s8
    resource: "/papers/helm/b-1-9-mmlu.md"
    title: "Holistic Evaluation of Language Models: B.1.9 MMLU (p. 125)"
  - id: s9
    resource: "/papers/helm/b-1-8-truthfulqa.md"
    title: "Holistic Evaluation of Language Models: B.1.8 TruthfulQA (pp. 124–125)"
  - id: s10
    resource: "/papers/helm/3-1-taxonomy-part-1.md"
    title: "Holistic Evaluation of Language Models: 3.1 Taxonomy (part 1 of 2) (pp. 16–17)"
  - id: s11
    resource: "/papers/helm/3-2-selection.md"
    title: "Holistic Evaluation of Language Models: 3.2 Selection (pp. 18–19)"
  - id: s12
    resource: "/papers/helm/5-targeted-evaluations.md"
    title: "Holistic Evaluation of Language Models: 5 Targeted evaluations (p. 35)"
  - id: s13
    resource: "/papers/helm/4-1-taxonomy-part-1.md"
    title: "Holistic Evaluation of Language Models: 4.1 Taxonomy (part 1 of 2) (pp. 25–26)"
  - id: s14
    resource: "/papers/helm/4-2-selection.md"
    title: "Holistic Evaluation of Language Models: 4.2 Selection (pp. 26–27)"
  - id: s15
    resource: "/papers/helm/4-3-accuracy.md"
    title: "Holistic Evaluation of Language Models: 4.3 Accuracy (p. 27)"
  - id: s16
    resource: "/papers/helm/c-1-accuracy.md"
    title: "Holistic Evaluation of Language Models: C.1 Accuracy (p. 130)"
  - id: s17
    resource: "/papers/helm/10-what-is-missing.md"
    title: "Holistic Evaluation of Language Models: 10 What is missing (p. 77)"
  - id: s18
    resource: "/papers/foundation-models/4-4-2-intrinsic-evaluation-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.4.2 Intrinsic evaluation. (part 1 of 2) (pp. 91–92)"
  - id: s19
    resource: "/papers/foundation-models/4-4-3-extrinsic-evaluation-and-adaptation.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.4.3 Extrinsic evaluation and adaptation. (pp. 94–95)"
  - id: s20
    resource: "/papers/foundation-models/4-4-4-evaluation-design-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.4.4 Evaluation design. (part 2 of 2) (p. 96)"
---

# HELM scenarios and metrics

## Summary

[HELM](/papers/helm/overview.md) builds evaluation "top-down" from a taxonomy. A **scenario** is a (task, domain, language) triple, i.e. what we want the model to do. **Metrics** are the desiderata we care about. HELM picks 16 core scenarios and measures 7 metric categories on each: accuracy, [calibration](/topics/calibration.md), [robustness](/topics/robustness.md), [fairness](/topics/fairness.md), [bias](/topics/bias-and-stereotypes.md), [toxicity](/topics/toxicity.md) and [efficiency](/topics/efficiency.md). Measuring all of them on the same scenarios exposes the trade-offs between them ([1.1 HELM](/papers/helm/1-1-helm-part-1.md), pp. 3–4).

## What the papers say

### HELM
- **Why multi-metric:** most benchmarks centre accuracy and push other properties to separate datasets (e.g. toxicity to RealToxicityPrompts). HELM argues all desiderata should be measured "in the same contexts where we expect to deploy models" ([1.1 HELM](/papers/helm/1-1-helm-part-1.md), p. 4).
- **Coverage:** 98 of the 112 possible (core scenario, metric) pairs are measured (87.5%) (p. 3).
- **Core scenarios:** 6 user-facing tasks: [question answering](/papers/helm/3-3-question-answering-part-1.md) (9 scenarios, including NaturalQuestions, NarrativeQA, QuAC, HellaSwag, OpenBookQA, TruthfulQA and MMLU), [information retrieval](/papers/helm/3-4-information-retrieval.md) (MS MARCO), [summarization](/papers/helm/3-5-summarization-part-1.md) (CNN/DailyMail, XSUM), [sentiment analysis](/papers/helm/3-6-sentiment-analysis.md) (IMDB), [toxicity detection](/papers/helm/3-7-toxicity-detection.md) (CivilComments) and [miscellaneous text classification](/papers/helm/3-8-miscellaneous-text-classification.md) (RAFT). Scenario descriptions are in appendix B, e.g. [B.1.9 MMLU](/papers/helm/b-1-9-mmlu.md) and [B.1.8 TruthfulQA](/papers/helm/b-1-8-truthfulqa.md).
- **Taxonomy source:** the task space comes from the ACL 2022 list of tracks, with each track expanded into its canonical tasks ([3.1 Taxonomy](/papers/helm/3-1-taxonomy-part-1.md), p. 16). Selection is explained in [3.2 Selection](/papers/helm/3-2-selection.md).
- **Targeted evaluations:** language, knowledge, reasoning, memorization & copyright, disinformation, bias and toxicity, on 26 extra scenarios ([5 Targeted evaluations](/papers/helm/5-targeted-evaluations.md), p. 35).
- **Metric taxonomy and selection:** [4.1 Taxonomy](/papers/helm/4-1-taxonomy-part-1.md) and [4.2 Selection](/papers/helm/4-2-selection.md) (pp. 25–27). Accuracy is an umbrella term for each scenario's standard metric: exact match for classification, F1 for QA, MRR/NDCG for retrieval, ROUGE for summarization. Because it is averaged over instances, minority subpopulations can have low accuracy even when the average is high ([4.3 Accuracy](/papers/helm/4-3-accuracy.md), p. 27; [C.1](/papers/helm/c-1-accuracy.md)).
- **What is missing:** missing scenarios, metrics, targeted evaluations, models and adaptation methods are listed in [10 What is missing](/papers/helm/10-what-is-missing.md) (pp. 77–80).

### Foundation Models report
- The earlier CRFM report splits evaluation of foundation models into [intrinsic](/papers/foundation-models/4-4-2-intrinsic-evaluation-part-1.md) and [extrinsic](/papers/foundation-models/4-4-3-extrinsic-evaluation-and-adaptation.md) evaluation. It expects the desiderata for foundation models to rarely be singular ([4.4.4 Evaluation design](/papers/foundation-models/4-4-4-evaluation-design-part-2.md), p. 96).

## Related topics
- [Calibration](/topics/calibration.md) · [Robustness](/topics/robustness.md) · [Fairness](/topics/fairness.md) · [Bias and stereotypes](/topics/bias-and-stereotypes.md) · [Toxicity](/topics/toxicity.md) · [Efficiency](/topics/efficiency.md)
- [MMLU](/topics/mmlu.md) · [TruthfulQA](/topics/truthfulqa.md)
