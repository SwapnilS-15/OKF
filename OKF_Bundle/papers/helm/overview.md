---
type: Paper
title: Holistic Evaluation of Language Models (HELM)
description: Stanford CRFM's benchmark and paper that evaluates 30 language models on 42 scenarios with 7 metrics (accuracy, calibration, robustness, fairness, bias, toxicity, efficiency) under standardized conditions.
tags: [paper, helm, evaluation, benchmark, stanford, crfm]
aliases: [HELM, Holistic Evaluation, Liang et al. 2022, HELM benchmark]
authors: Percy Liang, Rishi Bommasani, Tony Lee, Dimitris Tsipras, Dilara Soylu, Michihiro Yasunaga, Yian Zhang, Deepak Narayanan, Yuhuai Wu, et al. (Stanford Center for Research on Foundation Models)
year: 2022
pages_total: 162
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/abstract.md"
    title: "Holistic Evaluation of Language Models: Abstract (pp. 1–2)"
  - id: s2
    resource: "/papers/helm/1-1-helm-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.1 HELM (part 1 of 4) (pp. 3–4)"
  - id: s3
    resource: "/papers/helm/7-adaptation-via-prompting-part-1.md"
    title: "Holistic Evaluation of Language Models: 7 Adaptation via prompting (part 1 of 2) (pp. 45–46)"
  - id: s4
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s5
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s6
    resource: "/papers/helm/1-2-empirical-findings-part-4.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 4 of 4) (pp. 9–10)"
---

# Holistic Evaluation of Language Models (HELM)

**Authors:** Percy Liang, Rishi Bommasani, Tony Lee and others (Stanford Center for Research on Foundation Models, CRFM) · **Pages:** 162 · **Source PDF:** `data/raw/Holistic_Eval.pdf`

## What it is

HELM aims "to improve the transparency of language models" ([Abstract](/papers/helm/abstract.md), p. 1). It has two levels: an abstract **taxonomy** of scenarios (use cases) and metrics (desiderata), and a concrete set of implemented scenarios and metrics chosen for coverage, value and feasibility. It is meant to be a *living* benchmark that also states clearly what it leaves out ([1.1 HELM](/papers/helm/1-1-helm-part-1.md), p. 3). See [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md).

## Three design elements

1. **Broad coverage, with incompleteness recognized:** 16 core scenarios, i.e. (task, domain, language) triples, across 6 user-facing tasks such as question answering, information retrieval, summarization and toxicity detection. English only ([1.1 HELM](/papers/helm/1-1-helm-part-1.md), p. 3).
2. **Multi-metric measurement:** 7 metrics ([accuracy](/topics/helm-scenarios-and-metrics.md), [calibration](/topics/calibration.md), [robustness](/topics/robustness.md), [fairness](/topics/fairness.md), [bias](/topics/bias-and-stereotypes.md), [toxicity](/topics/toxicity.md), [efficiency](/topics/efficiency.md)). 98 of the 112 possible (core scenario, metric) pairs are measured (87.5%). There are also 7 targeted evaluations on 26 scenarios (knowledge, reasoning, memorization/copyright, disinformation, …).
3. **Standardization:** 30 models (open, limited-access and closed) are evaluated on all 42 scenarios under the same conditions. Before HELM, models had been evaluated on just 17.9% of the core scenarios on average. HELM raises this to 96.0% ([Abstract](/papers/helm/abstract.md), p. 1). Prompting uses 5 in-context examples ([7 Adaptation via prompting](/papers/helm/7-adaptation-via-prompting-part-1.md), p. 45).

**Scale:** 4,939 runs, about 12.2 billion tokens, 17.4 million queries, $38,001 in commercial API costs and about 19,500 GPU hours ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 6).

## Selected findings (of 25)

- **Instruction tuning helps broadly:** text-davinci-002 was best on accuracy, robustness and fairness. Anthropic-LM v4-s3 (52B) was in the top 3 on all three despite being more than 10× smaller than TNLG v2 (530B). See [instruction tuning](/topics/instruction-tuning.md) ([1.2](/papers/helm/1-2-empirical-findings-part-1.md), p. 6).
- **Open vs. closed gap:** current open models trail the non-open ones on all core scenarios (p. 6).
- **Calibration** vs accuracy depends on the scenario: on HellaSwag, higher accuracy means worse calibration; on OpenBookQA, better (p. 6).
- **Robustness:** TNLG v2 drops from 72.6% to 38.9% on NarrativeQA under perturbations (p. 7).
- **Reasoning:** code models are best. code-davinci-002 reaches 52.1% on GSM8K against 35.0% for the next model ([1.2 part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8).
- **Knowledge:** text-davinci-002 gets 62.0% on [TruthfulQA](/topics/truthfulqa.md), against 36.2% for second place ([1.2 part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8).
- **Prompt sensitivity:** all models are sensitive to prompt format and choice of in-context examples. OPT (175B) on HellaSwag gets 79.1% with separate 0-shot prompts per answer, but 30.2% when answer choices are shown together in one 5-shot prompt ([1.2 part 4](/papers/helm/1-2-empirical-findings-part-4.md), p. 9). See [in-context learning](/topics/in-context-learning.md).
- **Scale:** within a model family, scale reliably predicts accuracy. All models that win head-to-head accuracy comparisons well above chance have at least 50B parameters ([1.2 part 4](/papers/helm/1-2-empirical-findings-part-4.md), p. 10). See [scaling laws](/topics/scaling-laws.md).

## Related
- Companion report from the same centre: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md).
- Topics: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md), [data contamination](/topics/data-contamination.md), [MMLU](/topics/mmlu.md).
