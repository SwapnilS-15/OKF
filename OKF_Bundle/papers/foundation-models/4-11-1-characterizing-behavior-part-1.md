---
type: Paper Section
title: "4.11.1 Characterizing behavior. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.11 Interpretability › 4.11.1 Characterizing behavior. (part 1 of 2), pp. 124–125."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.11 Interpretability", "4.11.1 Characterizing behavior."]
pages: [124, 125]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=124"
    title: "On the Opportunities and Risks of Foundation Models, pp. 124–125"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.11.1 Characterizing behavior. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.11 Interpretability › 4.11.1 Characterizing behavior. · pp. 124–125*

[p. 124]

The simplest understanding of a technology is widely taken to be knowing what the technology does. This seemingly straightforward question is significantly challenging for foundation models, due to the myriad unforeseen behaviors and tasks that these models are capable of performing.

Task-specific neural network models are trained to perform a single task in a single domain, e.g., image classification. Their task and the input and output domains are therefore clear; yet even for these models it can be challenging to know exactly what the model will do, given a particular input. For instance, model behaviors can unexpectedly differ greatly for two perceptually similar inputs [Garg and Ramakrishnan 2020; Jin et al. 2020] or two subpopulations of the same data (stratified, for example, by race or gender [Hovy and Søgaard 2015; Blodgett et al. 2016; Tatman 2017; Buolamwini and Gebru 2018]).

This challenge of characterizing a model’s behavior is amplified manyfold for foundation models. The space of tasks that the model is able to perform is generally large and unknown, the input and output domains are often high-dimensional and vast (e.g., language or vision), and the models are less restricted to domain-specific behaviors or failure modes. Consider, for example, the surprising ability of GPT-3 to be trained on large language corpora and to subsequently develop the ability to generate mostly-functional snippets of computer programs. A key challenge for characterizing the behavior of foundation models is therefore to identify the capabilities that it has. Even further, for each task that a foundation model can perform, and there may be many or infinitely many, all

[p. 125]

the challenges remain that one faces when trying to understand the behavior of much simpler, task-specific models.

Characterizing each ‘task’ that a foundation model can perform is further complicated by their one model–many models nature (see Figure 23). Again taking GPT-3 as an example, it was shown that it can be tailored to many tasks through simple prompting (see §4.3: adaptation). Yet, each task can be specified through many possible prompts and slight variations in prompts can result in meaningful changes of model behavior. For instance, the task of sentiment classification of a movie review can be specified by presenting the movie review followed by ‘Her sentiment towards the film was...’ or ‘My overall feeling was that the movie was...’; despite these prompts appearing to pose closely related tasks, GPT-3 will exhibit different response accuracies for each prompt [Zhao et al. 2021]. Observations like these raise important questions regarding the relationship between the characteristics of prompts and the resulting model behaviors. Specifically, can meaningfully different responses to seemingly similar prompts actually be considered as resulting from the same model or do they result from highly distinct model mechanisms, and does characterizing the behaviors of the foundation model (or its adapted derivatives) in one task truly aid in characterizing the behaviors of other possible adaptations of the model?

To identify the capabilities that a foundation model has and those it is missing, researchers can utilize controlled evaluations. Here, domain experts design prompts that are known to require a particular competence and then study the ability of a model to respond correctly to these prompts [Papadimitriou and Jurafsky 2020; Lu et al. 2021a; Kataoka et al. 2020; Wu et al. 2021c; Xie et al. 2021a; Koh et al. 2021]. For example, psycholinguists have designed prompts that require a language model to choose between a grammatically correct sentence and the same sentence with a specific grammatical inaccuracy; knowing whether the model consistently prefers the grammatically correct sentence over its grammatically incorrect counterpart tells us whether the model has the particular grammatical competence required to identify this inaccuracy [Linzen et al. 2016].

## Links

- Topic: [Explainability and interpretability](/topics/explainability-and-interpretability.md)
- Continues in: [4.11.1 Characterizing behavior. (part 2)](/papers/foundation-models/4-11-1-characterizing-behavior-part-2.md)
- Parent section: [4.11 Interpretability](/papers/foundation-models/4-11-interpretability.md)
- Previous section: [4.11 Interpretability](/papers/foundation-models/4-11-interpretability.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
