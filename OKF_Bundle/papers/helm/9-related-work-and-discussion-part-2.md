---
type: Paper Section
title: "9 Related work and discussion (part 2 of 2)"
description: "HELM, 9 Related work and discussion (part 2 of 2), pp. 76–77."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["9 Related work and discussion"]
pages: [76, 77]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=76"
    title: "Holistic Evaluation of Language Models, pp. 76–77"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9 Related work and discussion (part 2 of 2)

*Holistic Evaluation of Language Models › 9 Related work and discussion · pp. 76–77*

[p. 76]

More than a decade later, with the rise of deep learning in the 2010s (Collobert & Weston, 2008; Turian et al., 2010; Collobert et al., 2011; Socher et al., 2011a;b; Sutskever et al., 2011; Mikolov et al., 2013; Pennington et al., 2014; Sutskever et al., 2014; Bahdanau et al., 2015; Luong et al., 2015; Vaswani et al., 2017), larger benchmarks such as SNLI (Bowman et al., 2015) and SQuAD (Rajpurkar et al., 2016) were developed to provide both adequate data for training systems in addition to evaluating systems. This parallels concurrent developments in other areas of AI: most notably, the ImageNet benchmark (Deng et al., 2009) that shaped modern computer vision. Like their predecessors, these benchmarks assign each model a single score (e.g. the SQuAD F1 score) to measure the accuracy for a single task.

As more general-purpose approaches to NLP grew, often displacing more bespoke task-specific approaches, new benchmarks such as SentEval (Conneau & Kiela, 2018), DecaNLP (McCann et al., 2018), GLUE (Wang et al., 2019b), and SuperGLUE (Wang et al., 2019a) co-evolved to evaluate their capabilities. In contrast to the previous class of benchmarks, these benchmarks assign each model a vector of scores to measure the accuracy for a suite of scenarios. In some cases, these benchmarks also provide an aggregate score (e.g. the GLUE score, which is the average of the accuracies for each of the constituent scenarios).

More recently, this theme of meta-benchmarks that assess model accuracy across a range of tasks has continued (see Bommasani et al., 2021, §4.4.3): for example, GEM (Gehrmann et al., 2021) provides a suite for natural language generation tasks, XTREME (Hu et al., 2020) provides a suite for tasks spanning numerous languages, and GEMv2 (Gehrmann et al., 2022a) provides a suite for generation across languages.

the

startup

ecosystem

for

foundation

models:

[https://www.scalevp.com/blog/](https://www.scalevp.com/blog/introducing-the-scale-generative-ai-index)

78See

emerging

[introducing-the-scale-generative-ai-index](https://www.scalevp.com/blog/introducing-the-scale-generative-ai-index)

[p. 77]

This approach is also the dominant approach to language model evaluation, often with even broader collections: Brown et al. (2020) popularized the approach in their work on GPT-3, where they evaluated on 42 datasets. Indeed, this is the approach used in all the works that introduced models we evaluate in this work. Efforts like the EleutherAI Language Model Evaluation Harness (Gao et al., 2021b), HuggingFace’s Evaluate library (von Werra et al., 2022), and Big-Bench (Srivastava et al., 2022) have centralized and expanded these evaluations into systematic repositories.

Situated against this landscape, what differentiates our work is our holistic approach, which manifests in both our benchmark design process and our concrete benchmark. HELM is the byproduct of an explicit two-step process: we taxonomize the space for language model evaluation, structured around use cases (scenarios) and desiderata (metrics), and then systematically select points in a way that reflects our priorities. This makes explicit the aspiration, the concrete benchmark, and, consequently, what our benchmark lacks that we should aspire to evaluate. More simply, our concrete benchmark differs from both traditional benchmarks like ImageNet that assign a single score (i.e. the ImageNet accuracy) and meta-benchmarks like GLUE that assign a score vector (i.e. the accuracies on the GLUE datasets) to each model. Instead, we assign a score matrix to each model: for each use case, we report scores across several desiderata (e.g. accuracy, calibration, robustness, fairness, efficiency).

Independent of the fact we measure holistically, one may wonder what the relationship is between the scenarios we select and those evaluated in prior works. To help understand this relationship, in Appendix F, we document the scenarios that were evaluated for in past work (e.g. the scenarios evaluated by Chowdhery et al. (2022) in the PaLM paper or by Gao et al. (2021b) in the EleutherAI Language Model Evaluation Harness) as well as past results for the models we evaluate on our scenarios (e.g. the **HellaSwag** accuracy reported by Brown et al. (2020) in the GPT-3 paper). Further, to build on BIG-Bench specifically, we highlight that our codebase integrates all BIG-Bench scenarios, augmented with metrics beyond accuracy and the ability to evaluate all models we support. We emphasize that at this time, no common standard exists for language modeling evaluation, especially as the capabilities, harms, and limitations of these models are still being understood through the ongoing design of evaluations. We believe that establishing such a standard is necessary for the ecosystem to mature, and that holistic approaches are integral for building just standards.

## Links

- Previous part: [9 Related work and discussion (part 1)](/papers/helm/9-related-work-and-discussion-part-1.md)
- Next section: [10 What is missing](/papers/helm/10-what-is-missing.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
