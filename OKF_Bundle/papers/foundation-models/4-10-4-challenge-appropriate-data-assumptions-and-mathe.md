---
type: Paper Section
title: "4.10.4 Challenge: appropriate data assumptions and mathematical tools."
description: "Foundation Models report, 4 TECHNOLOGY › 4.10 Theory › 4.10.4 Challenge: appropriate data assumptions and mathematical tools., p. 122."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.10 Theory", "4.10.4 Challenge: appropriate data assumptions and mathematical tools."]
pages: [122, 122]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=122"
    title: "On the Opportunities and Risks of Foundation Models, p. 122"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.10.4 Challenge: appropriate data assumptions and mathematical tools.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.10 Theory › 4.10.4 Challenge: appropriate data assumptions and mathematical tools. · p. 122*

[p. 122]

Understanding the interface between pretraining and adaptation phases requires a more careful study of data distributions than in traditional supervised learning. This is because the pretraining and task adaptation distributions are inherently different. By definition, foundation models are trained on raw data that is typically extremely diverse and task-agnostic, while the adaptation data depends heavily on the task. Similarly, in-context learning emerges as a result of learning to generate data that looks like the pretraining distribution, and thereby understanding in-context learning requires careful modeling of the pretraining data. Hence answering the central questions around foundation models requires realistic and interpretable assumptions that are also amenable to analysis. Recent works either assume certain properties of the population data, e.g., the expansion property in HaoChen et al. [2021a]; Wei et al. [2020b], or that the population data is generated from latent variable models with some structure [Saunshi et al. 2020a; Wei et al. 2021; Arora et al. 2016; Lee et al. 2020a; Zhang and Hashimoto 2020; Tosh et al. 2021].

We generally lack mathematical tools for relating properties of foundation models to the structure in the population data distribution. HaoChen et al. [2021a] applies spectral graph theory to leverage the inner-class connectivity in the population distribution. More precise characterization of ˆ𝜃FM via probabilistic and analytical derivations is possible for latent variable models, but so far restricted to relatively simple ones. The community will significantly benefit from more systematic and general mathematical tools to address this question.

It is also highly desirable to define simple toy cases so that theoreticians can precisely compare the strengths of various tools and analyses. For example, HaoChen et al. [2021a] and Wei et al. [2020b] consider the mixture of manifolds problem which might potentially be a good simplified test bed for vision applications. We need more interesting test beds for discrete domains such as NLP. We believe that tractable theoretical models which capture relevant properties of real datasets are a crucial step towards placing foundation models on solid theoretical footing.

## Links

- Parent section: [4.10 Theory](/papers/foundation-models/4-10-theory.md)
- Previous section: [4.10.2 Why is the pretraining-adaptation interface interesting?.](/papers/foundation-models/4-10-2-why-is-the-pretraining-adaptation-interface-inte-part-2.md)
- Next section: [4.11 Interpretability](/papers/foundation-models/4-11-interpretability.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
