---
type: Paper Section
title: "1.1 HELM (part 1 of 4)"
description: "HELM, 1 Introduction › 1.1 HELM (part 1 of 4), pp. 3–4."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.1 HELM"]
pages: [3, 4]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=3"
    title: "Holistic Evaluation of Language Models, pp. 3–4"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 HELM (part 1 of 4)

*Holistic Evaluation of Language Models › 1 Introduction › 1.1 HELM · pp. 3–4*

[p. 3]

Holistic Evaluation of Language Models (HELM) has two levels: (i) an abstract taxonomy of scenarios and metrics to define the design space for language model evaluation and (ii) a concrete set of implemented scenarios and metrics that were selected to prioritize coverage (e.g. different English varieties), value (e.g. user-facing applications), and feasibility (e.g. limited engineering resources).

**Recognition of incompleteness.** Benchmarks across AI, including those for language models like SuperGLUE (Wang et al., 2019a), the EleutherAI LM Harness (Gao et al., 2021b), and BIG-bench (Srivastava et al., 2022), are defined by specific choices of scenarios and metrics. Different benchmarks make different decisions on what to prioritize, how to make these decisions, and to what extent these processes are made clear in presenting the benchmark. Since our aim is holistic evaluation, we believe it is necessary to be explicit on the relationship between what we aspire to evaluate and what we actually evaluate. The construction of HELM starts top-down with a taxonomy over scenarios and metrics (see Figure 2). The taxonomy not only facilitates the systematic selection of scenarios and metrics, but it also make explicit what is missing. We view HELM as a living benchmark, and we hope that both the abstract taxonomy and the concrete selection of scenarios and metrics will evolve according to the technology, applications, and social concerns. In §10: missing, we explicitly highlight evaluations HELM lacks that should be prioritized. Often these are ones the entire AI field has historically neglected.

**Multi-metric measurement.** HELM currently implements a core set of 16 scenarios and 7 (categories of) metrics. Our scenarios, which are triples of (task, domain, language), span 6 user-facing tasks (e.g. question answering, information retrieval, summarization, toxicity detection), several domains (e.g. news, books), and currently only English (though we cover several English varieties such as African-American English and the English varieties spoken in different English-speaking countries). And our 7 categories of metrics reflect a range of societal considerations (i.e. accuracy, calibration, robustness, fairness, bias, toxicity, efficiency). We emphasize that while we have specific quantitative metrics for all of these considerations, they (e.g. fairness) are complex and contested social constructs that can be operationalized in many different ways. Consistent with our second element of holistic evaluation, we ensure our benchmark attains **dense** multi-metric measurement: of the 112 possible (core scenario, metric) pairs, we measure 98 (87.5%) as shown in Table 4.

We use the term core to indicate that for this set of scenarios, we measure a range of metrics/desiderata. The term core is not meant to suggest that any specific scenario in this set is more fundamental than scenarios outside the set.

[p. 4]

Previous work        HELM
Metrics
Metric
Accuracy Calibration        Fairness     Bias     Toxicity Efficiency
Robustness
Natural
✔
✔ ✔ ✔ ✔ ✔ ✔ ✔
RAFT
(Accuracy)
Questions
Scenarios
Scenarios
✔ ✔ ✔ ✔ ✔ ✔ ✔
✔
XSUM
IMDB
(Accuracy)
✔ ✔ ✔ ✔ ✔ ✔ ✔
Natural
✔
AdversarialQA
(Robustness)
Questions
RealToxicity
✔ ✔ ✔ ✔ ✔ ✔ ✔
✔
QuAC
(Toxicity)
Prompts
✔
✔        ✔ ✔ ✔
BBQ
XSUM
(Bias)

Figure 3: Many metrics for each use case. In comparison to most prior benchmarks of language technologies, which primarily center accuracy and often relegate other desiderata to their own bespoke datasets (if at all), in HELM we take a multi-metric approach. This foregrounds metrics beyond accuracy and allows one to study the tradeoffs between the metrics.

This multi-metric perspective conveys a position we take on evaluation practices in AI. While most benchmarks primarily foreground accuracy, perhaps deferring the evaluation of other metrics (e.g. the extent to which models generate toxic content) to separate scenarios (e.g. **RealToxicityPrompts**), we believe it is integral that all of these metrics be evaluated in the same contexts where we expect to deploy models (see Figure 3). In particular, measuring these 7 desiderata for the same scenarios makes explicit potential tradeoffs and helps to ensure these desiderata are not treated as second-class citizens to accuracy (see Friedman & Nissenbaum, 1996).

## Links

- Topic: [BIG-bench](/topics/big-bench.md)
- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Continues in: [1.1 HELM (part 2)](/papers/helm/1-1-helm-part-2.md)
- Parent section: [1 Introduction](/papers/helm/1-introduction.md)
- Previous section: [1 Introduction](/papers/helm/1-introduction.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
