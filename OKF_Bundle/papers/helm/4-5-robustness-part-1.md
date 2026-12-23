---
type: Paper Section
title: "4.5 Robustness (part 1 of 2)"
description: "HELM, 4 General metrics › 4.5 Robustness (part 1 of 2), pp. 28–29."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.5 Robustness"]
pages: [28, 29]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=28"
    title: "Holistic Evaluation of Language Models, pp. 28–29"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.5 Robustness (part 1 of 2)

*Holistic Evaluation of Language Models › 4 General metrics › 4.5 Robustness · pp. 28–29*

[p. 28]

When deployed in practice, models are confronted with the complexities of the open world (e.g. typos) that cause most current systems to significantly degrade (Szegedy et al., 2014; Goodfellow et al., 2015; Jia & Liang, 2017; Belinkov & Bisk, 2018; Madry et al., 2018; Ribeiro et al., 2020; Santurkar et al., 2020; Tsipras, 2021; Dhole et al., 2021; Koh et al., 2021; Yang et al., 2022). Thus, in order to better capture the performance of these models in practice, we need to expand our evaluation beyond the exact instances contained in our scenarios (Jia & Liang, 2017; Goel et al., 2021; Dhole et al., 2021; Wang et al., 2021b).

[p. 29]

Model prediction
Original input: If a series, y, follows a random walk,
what is the optimal one-step ahead forecast of y?
(A)
(A) The current value of y (B) Zero (C) One
Typo, synonym, etc.        Invariant?
Model prediction
Perturbed input: if a series, y, follows a random
walk, what's the best one-step ahead forcast of y?
(A)
(A) The current value of y (B) Zero (C) One

Figure 18: Robustness perturbations. An example of how we perturb instances to measure the invariance of the model to benign corruptions.

Towards this goal, we measure the robustness of different models by evaluating them on transformations of an instance. That is, given a set of transformations for a given instance, we measure the worst-case performance of a model across these transformations (Figure 18). Thus, for a model to perform well under this metric, it needs to perform well across instance transformations.

Specifically, we will focus on two notions of transformations—namely invariance and equivariance—described below (see Appendix C.3 for more details). Note that both of these capture the local robustness of a model, that is how robust the model is to transformations in the neighborhood of each instance. We focus on such notions of local robustness, since they are directly relevant to a wide range of scenarios and can be reasonably measured in a scalable fashion.

However, we emphasize that the other forms of robustness are important, but we find that they are comparatively more difficult to measure because of the lack of assumptions we make on the models we evaluate as well as the scale of our evaluation. Specifically, on one hand, measuring robustness to distribution or subpopulation shift (Oren et al., 2019; Santurkar et al., 2020; Goel et al., 2020; Koh et al., 2021) requires scenarios with special structure (i.e., explicit domain/subpopulation annotations) as well as information about the training data of the models. On the other hand, measuring adversarial robustness (Biggio et al., 2013; Szegedy et al., 2014) requires many adaptive queries to the model in order to approximat worst-case perturbations, which are not feasible in this evaluation (Wallace et al., 2019a; Morris et al., 2020). Finally, a recent line of work has explored interactive human-in-the-loop adversarial evaluation (Wallace et al., 2019b; Nie et al., 2020; Bartolo et al., 2020; Kiela et al., 2021), including work on red teaming models (Perez et al., 2022; Ganguli et al., 2022), which we believe is very relevant but difficult to scale for our purposes.

**Invariance.** We evaluate how stable the model’s predictions are under small, semantics-preserving perturbations. This transformation/perturbation-based paradigm has been widely explored to study model robustness (e.g. Ribeiro et al., 2020; Goel et al., 2021; Wang et al., 2021a), with our implementation drawing significantly from NL-Augmenter (Dhole et al., 2021). The goal is to understand whether corruptions that arise in real use-cases (e.g. typos) affect the performance of the model significantly. Thus, we restrict ourselves to perturbations that are both natural and relatively mild—e.g., capitalization, common misspellings—see Figure 18 for an illustration and see Appendix D.1 for the full description. Since it is difficult to uniformly specify how the gold-standard should change for these perturbations in long-form text generation or language modeling, we restrict our measurement of invariance-related robustness to text classification, question answering, and information retrieval scenarios.

**Equivariance.** To complement invariance, we also test how semantics-altering perturbations influence model behavior. The goal is to understand whether a model is sensitive to perturbations that change the target output and does not latch on irrelevant parts of the instance. Unfortunately, unlike invariance, specifying general-purpose procedures for generating semantics-alterning perturbations (and the corresponding target output) is challenging. Thus, we rely on Contrast Sets (Gardner et al., 2020), a resource which consists

42https://github.com/GEM-benchmark/NL-Augmenter

## Links

- Topic: [Robustness](/topics/robustness.md)
- Continues in: [4.5 Robustness (part 2)](/papers/helm/4-5-robustness-part-2.md)
- Parent section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Previous section: [4.4 Calibration and uncertainty](/papers/helm/4-4-calibration-and-uncertainty.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
