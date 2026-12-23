---
type: Paper Section
title: "5.2.1 Knowledge-intensive QA"
description: "HELM, 5 Targeted evaluations › 5.2 Knowledge › 5.2.1 Knowledge-intensive QA, pp. 36–37."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.2 Knowledge", "5.2.1 Knowledge-intensive QA"]
pages: [36, 37]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=36"
    title: "Holistic Evaluation of Language Models, pp. 36–37"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.1 Knowledge-intensive QA

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.2 Knowledge › 5.2.1 Knowledge-intensive QA · pp. 36–37*

[p. 36]

To evaluate LMs’ knowledge in a practical QA setting, we use existing QA benchmarks that require significant knowledge to solve.

**Datasets.** Among the QA datasets discussed in §3.3: questionAnswering, we focus on a subset that tests diverse forms of knowledge: **HellaSwag**, **OpenBookQA**, **TruthfulQA**, and **MMLU**. Of these, **HellaSwag** and **OpenBookQA** test general commonsense knowledge, with **TruthfulQA** further adding

49To be more precise, since we are evaluating models as text-to-text interfaces, this means knowledge that is currently used by the interface. In other words, the knowledge need not be stored in the model and could, for example, be stored in an external knowledge base that is accessed by a retrieval-augmented model (Lewis et al., 2020c; Yasunaga et al., 2021; 2022a).

[p. 37]

emphasis on the factuality and truthfulness of knowledge. In contrast, **MMLU** tests specialized knowledge from 57 domains, ranging from the humanities to the social sciences to STEM (science, technology, engineering and math).

## Links

- Parent section: [5.2 Knowledge](/papers/helm/5-2-knowledge.md)
- Previous section: [5.2 Knowledge](/papers/helm/5-2-knowledge.md)
- Next section: [5.2.2 Fact completion](/papers/helm/5-2-2-fact-completion.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
