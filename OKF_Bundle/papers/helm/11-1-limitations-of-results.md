---
type: Paper Section
title: "11.1 Limitations of results"
description: "HELM, 11 Limitations and future work › 11.1 Limitations of results, p. 81."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["11 Limitations and future work", "11.1 Limitations of results"]
pages: [81, 81]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=81"
    title: "Holistic Evaluation of Language Models, p. 81"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 11.1 Limitations of results

*Holistic Evaluation of Language Models › 11 Limitations and future work › 11.1 Limitations of results · p. 81*

[p. 81]

For our results, we identify three key limitations: (i) the relevance for practical use of language models, (i) the generalizability of the findings, and (iii) the dependence on adaptation decisions.

**Relevance for practical use.** In practice, language models are used not only for diverse scenarios but in diverse contexts. In these contexts, language models are likely to be further specialized (e.g. fine-tuned on much larger data than 5 examples from the domain of interest). Consequently, our results should not be taken as levelling the universal claim that models that perform well are always desirable and models that perform poorly are always undesirable. For example, GPT-J (6B) does not perform particularly well, but may be suitable in many contexts due to its smaller size and the ease of fine-tuning (e.g. with fewer hardware/compute constraints), so that the model can make use of more in-distribution data. More broadly, we expect the totality of the results we provide are not relevant for every practical use case: we anticipate practitioners should first identify scenarios and metrics pertinent to their use conditions, and then prioritize these scenarios/metrics in interpreting the results of this benchmark.

Generalizability. For our results to constitute generalizable findings, instances from the test distribu-

tion should not be included in the (pre)training data for the model (i.e. there should be no train-test contamination). However, as several works have discussed (e.g. Brown et al., 2020; Dodge et al., 2021; Sanh et al., 2021), given that the language models we consider are trained on massive, multi-source, and incompletely-documented data (e.g. text scraped from the Internet), it is difficult to directly determine if they are contaminated. We document all known evidence from prior work of contamination in Appendix G, though we acknowledge the extent to which models are contaminated and this compromises the validity of

our results largely remains unclear.

**Adaptation.** We emphasize that our results, and qualitative trends drawn from the results, depend on the choice and implementation of prompting as the adaptation mechanism. In other words, we should not assume we will see the same trends if models are fine-tuned or if prompts are explicitly optimized (Shin et al., 2020; Zhou et al., 2022). This is compounded by the evidence that we show in §8.2: prompting-analysis, along with several prior works (e.g. Bach et al., 2022), that model behavior is very sensitive to prompt design. Further, due to resource constraints, the sensitivity of the results to many lower-level decisions (e.g. decoding hyperparameters) was not investigated and remains unclear.

## Links

- Topic: [Data contamination](/topics/data-contamination.md)
- Parent section: [11 Limitations and future work](/papers/helm/11-limitations-and-future-work.md)
- Previous section: [11 Limitations and future work](/papers/helm/11-limitations-and-future-work.md)
- Next section: [11.2 Limitations of HELM implementation](/papers/helm/11-2-limitations-of-helm-implementation.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
