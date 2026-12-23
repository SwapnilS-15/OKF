---
type: Paper Section
title: "2.4 Roadmap"
description: "HELM, 2 Preliminaries › 2.4 Roadmap, p. 15."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["2 Preliminaries", "2.4 Roadmap"]
pages: [15, 15]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=15"
    title: "Holistic Evaluation of Language Models, p. 15"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.4 Roadmap

*Holistic Evaluation of Language Models › 2 Preliminaries › 2.4 Roadmap · p. 15*

[p. 15]

```
Exact match                 :  0.571
ECE (10-bin)                :  0.221
Exact match (robustness)    :  0.551
Exact match (fairness)      :  0.524
Inference runtime           :  0.147
```

To evaluate a language model, we must specify a series of runs, where each run is defined by a (scenario, adaptation method, metric) triple. Each of these scenarios, adaptation, and metrics define a complicated and structured space, which one implicitly navigates to make decisions in evaluating a language model. Central to our approach to holistic evaluation is that we make both the space and the decision explicit. In §3: core-scenarios and §4: metrics, we first taxonomize both spaces and then systematically select points from the spaces. This specifies our abstract aspiration and our concrete implementation, which together define HELM. Distinguishing these steps also helps clarify what is fundamentally possible vs. what we, as a specific collective of benchmark designers, chose to prioritize and emphasize. Then, we evaluate 30 models by making a specific choice for adaptation procedure (i.e. 5-shot prompting), though we emphasize many other adaptation procedures could be considered.

## Links

- Parent section: [2 Preliminaries](/papers/helm/2-preliminaries.md)
- Previous section: [2.3 Metrics](/papers/helm/2-3-metrics.md)
- Next section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
