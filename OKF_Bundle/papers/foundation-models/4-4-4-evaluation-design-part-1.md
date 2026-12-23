---
type: Paper Section
title: "4.4.4 Evaluation design. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.4 Evaluation › 4.4.4 Evaluation design. (part 1 of 2), p. 95."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.4 Evaluation", "4.4.4 Evaluation design."]
pages: [95, 95]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=95"
    title: "On the Opportunities and Risks of Foundation Models, p. 95"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.4.4 Evaluation design. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.4 Evaluation › 4.4.4 Evaluation design. · p. 95*

[p. 95]

In theory, the goal of evaluation is to measure and characterize various theoretical constructs (e.g., accuracy, robustness (§4.8: robustness), fairness (§5.1: fairness), efficiency (§4.5: systems), environmental impact (§5.3: environment)) in service of various purposes (i.e., progress, understanding, documentation). However, in practice, the utility of evaluation will be determined by how evaluations are designed and executed. For example, automated measurements of the generative capabilities of foundation models (e.g., their factual correctness) may poorly capture the nature of these qualities and, instead, human-in-the-loop evaluation may better contextualize these capabilities.

In considering the evaluation design we envision for foundation models and their adapted derivatives, we begin with the mechanics of evaluation. Traditionally, the evaluation of machine learning models has involved a large training set that is used to learn the model, an optional validation set that is used to set hyperparameters, and a test set to evaluate the generalization of the learned model to held-out data [Bishop 2006]. As a result, creating benchmarks to evaluate models has historically required large amounts of data, most of which is allocated towards training, which complicates the design of certain diagnostic or nuanced evaluations when data is scarce or expensive to attain [Rogers 2020, 2021]. In contrast, because the benefits of foundation models will often coincide with the sample efficiency of adaptation (i.e., few-shot or zero-shot capabilities) and the diversity of possible applications, we instead envision a regime where benchmarks for individual tasks are much smaller (since far less data needs to be provided as “training", i.e., adaptation, data) and are far more diverse (both to capture various capabilities in intrinsic evaluation and more strongly ground evaluation in ecologically valid ways [Bronfenbrenner 1977; de Vries et al. 2020] during extrinsic evaluation). This suggests that the nature of foundation models may cause a shift in nature of benchmarks (and the mentality of those constructing benchmarks), de-emphasizing quantity as a key priority in benchmarks as opposed to quality and diversity. The NLP community has begun to see the beginnings of such a regime with expansive and diverse benchmarks like BIG-Bench and FLEX [Bragg et al. 2021]; this paradigm lowers the barrier for benchmark design, thereby enabling the broader community to partake in evaluation design.

Alongside the mechanics of evaluation, the presentation of and interface to the evaluation results informs how these results will be used inform decision-making (e.g., new modelling approaches, model selection, auditing). Leaderboards have become the de facto paradigm in machine learning, whereby models are ranked by a specific and singular criterion (generally a form of accuracy). This approach has generally led to significant and rapid progress in system quality over time [e.g., Wang

60Current results, instead, suggest that different adaptation methods are better-suited to different types of foundation models and training objectives [Liu et al. 2021e; Lester et al. 2021].

61https://github.com/google/BIG-bench

62Traditionally, the design of benchmarks like ImageNet [Deng et al. 2009] and SQuAD [Rajpurkar et al. 2016] has been conducted by high-resourced research labs that can afford to pay for the creation of these datasets through crowdsourcing [Rogers 2020].

## Links

- Continues in: [4.4.4 Evaluation design. (part 2)](/papers/foundation-models/4-4-4-evaluation-design-part-2.md)
- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Previous section: [4.4.3 Extrinsic evaluation and adaptation.](/papers/foundation-models/4-4-3-extrinsic-evaluation-and-adaptation.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
