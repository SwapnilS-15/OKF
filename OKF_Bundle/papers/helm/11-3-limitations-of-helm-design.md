---
type: Paper Section
title: "11.3 Limitations of HELM design"
description: "HELM, 11 Limitations and future work › 11.3 Limitations of HELM design, p. 82."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["11 Limitations and future work", "11.3 Limitations of HELM design"]
pages: [82, 82]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=82"
    title: "Holistic Evaluation of Language Models, p. 82"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 11.3 Limitations of HELM design

*Holistic Evaluation of Language Models › 11 Limitations and future work › 11.3 Limitations of HELM design · p. 82*

[p. 82]

Given the nature of our benchmark design, we highlight the important question of aggregation (see Ethayarajh & Jurafsky, 2020; Ma et al., 2021). In comparison to prior work, where a model would receive a single score (e.g. SQuAD F1 accuracy) or a score vector (e.g. GLUE accuracies), we produce a more complex collection of results per-model (i.e. a score matrix of scenarios × metrics). We believe this is necessary to capture the complexity of the artifacts we characterize (Liao et al., 2021): the generality of language models and the plurality of desiderata we should require of such systems.

However, this complexity does come at a serious cost. For example, in comparison to benchmarks like ImageNet or SQuAD, we cannot simply rank models by accuracy to get a total order: we believe this correctly reflects the trade-offs that different models impose over the evaluation space. In other words, while it is possible for model A to be strictly better on every metric for every scenario than model B (i.e. strict Pareto dominance), in almost cases A is sometimes better and B is sometimes better when one is sufficiently holistic/expansive. To designate A or B as better requires making a judgment that (implicitly/explicitly) weighs the circumstances in which each is better than the other.

Practically, by significantly increasing the volume of results we report for each model, our benchmark could overload a consumer of the results, making it difficult to interpret or act upon them. By providing structure (e.g. taxonomizing scenarios and metrics, factorizing into core scenarios vs. specific components), we hope to retain clarity as we provide nuance. Overall, the detail of our benchmark exposes decision points for different stakeholders to prefer one model over the other based on their values, preferences, and circumstances (e.g. an organization deploying a model on mobile should assign higher priority to the efficiency results).

We leave the question of aggregating model performance to a single number (or a single number per scenario, or per metric) to future work. We do not believe there exists a universal aggregation that satisfies all preferences, reflects all values, or captures all circumstances appropriately. However, we do believe singlenumber metrics, though reductive, are useful practical tools to simplify decision-making.

85We do note that we perform paired bootstrap tests for all model comparisons made in the human evaluations (§8.5: humanevaluations).

86We this said, we note that using our holistic evaluation as an oracle of sorts, one then may be able to identify minimal evaluations that discriminate between different models. In other words, holistic, broad, and expansive evaluations like HELM complement and possibly could inform succinct unit-testing approaches like HANS (McCoy et al., 2019), CheckList (Ribeiro et al., 2020) and LMentry (Efrat et al., 2022).

87By analogy, single-number metrics like GDP and calories are very helpful in practice, albeit flawed and reductive in encoding the true complexities of the economy and nutrition.

## Links

- Parent section: [11 Limitations and future work](/papers/helm/11-limitations-and-future-work.md)
- Previous section: [11.2 Limitations of HELM implementation](/papers/helm/11-2-limitations-of-helm-implementation.md)
- Next section: [12 Conclusion](/papers/helm/12-conclusion-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
