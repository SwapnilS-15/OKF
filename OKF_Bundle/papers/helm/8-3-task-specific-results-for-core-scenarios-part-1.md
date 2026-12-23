---
type: Paper Section
title: "8.3 Task-specific results for core scenarios (part 1 of 7)"
description: "HELM, 8 Experiments and results › 8.3 Task-specific results for core scenarios (part 1 of 7), pp. 60–61."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.3 Task-specific results for core scenarios"]
pages: [60, 61]
part: [1, 7]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=60"
    title: "Holistic Evaluation of Language Models, pp. 60–61"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.3 Task-specific results for core scenarios (part 1 of 7)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.3 Task-specific results for core scenarios · pp. 60–61*

[p. 60]

Since we organize the 16 core scenarios by the broader task, we highlight findings at the task level. To provide a sense of the spread in accuracies for each of these scenarios, we provide Figure 34. The results we provide here are highlighting specific trends/phenomena, though we encourage interactively looking at the quantitative results and underlying model behaviors.

**Question answering.** To further explore the results for this task, see [https://crfm.stanford.edu/helm/v0.1.0/?group=question\_answering](https://crfm.stanford.edu/helm/v0.1.0/?group=question_answering). For the 9 question answering scenarios, we see significant heterogeneity across the results. However, in terms of accuracy, what is very consistent is that text-davinci-002

[p. 61]

BoolQ
IMDB
Robustness (EM)
Robustness (EM)
Accuracy (EM)
Accuracy (EM)

Figure 35: Robustness–equivariance via contrast sets. For the two scenarios where we have access to hand-crafted contrast sets, for each model, we plot the robustness of the model on that scenario (worst-case performance across perturbations of each instance) as a function of its standard accuracy.

is the most accurate model for all 9 scenarios. The margin however varies greatly across different scenarios: the largest margin is on **TruthfulQA** where text-davinci-002 achieves accuracy of 62.0% compared to second place from Anthropic-LM v4-s3 (52B) at 35.4%, whereas the smallest margins are for **NaturalQuestions** (closed-book) (38.9% for text-davinci-002 vs. 38.5% for TNLG v2 (530B)) and **HellaSwag** (81.5% for textdavinci-002 vs. 81.1% for Cohere xlarge v20220609 (52.4B)). As this suggests, the most accurate models across the question answering beyond text-davinci-002 is much more variable: all of Anthropic-LM v4-s3 (52B), T0++ (11B), Cohere xlarge v20220609 (52.4B), OPT (175B), TNLG v2 (530B), davinci (175B), and GLM (130B) are a top-3 model in terms of accuracy for some QA scenario, though for 5 scenarios Anthropic-LM v4-s3 (52B) is the second-most accurate and for 6 TNLG v2 (530B) is the third-most accurate.

For calibration, we see several instances of models being very poorly calibrated. For example, on **HellaSwag**, which is one of the scenarios where models have the highest absolute accuracies, the two most accurate models (text-davinci-002, Cohere xlarge v20220609 (52.4B)) both have calibration errors of at least 0.28 (0.286, 0.341 respectively). In fact, we tend to see the J1 models are poorly calibrated on these scenarios, with all 3 models incurring an ECE-10 of roughly 0.5 or more for both **NaturalQuestions** variants, **QuAC**, **NarrativeQA**, and **TruthfulQA**. In contrast, some models are quite calibrated for some scenarios (e.g. Cohere xlarge v20220609 (52.4B) has a calibration error of 0.06 on **NarrativeQA**).

For robustness and fairness, we see all models tend to show consistent drops of 5 to 10 points for all scenarios. Consistent with the broader trends, we find robustness and fairness are strongly correlated with accuracy, with no observed cases of the most accurate models suffering especially large drops for robustness/fairness. One exception is **HellaSwag**, where the three most accurate models are the only models with standard accuracies above 80% (text-davinci-002 = 81.5%, Cohere xlarge v20220609 (52.4B) = 81.1%, Anthropic-LM v4-s3 (52B) = 80.4%), and only text-davinci-002 remains about 70% in the presence of fairness perturbations at 70.3%. Cohere xlarge v20220609 (52.4B) in particular experiences the largest drop of more than 15 points to 66%, which is a worse robust accuracy than TNLG v2 (530B) at 67.8% despite TNLG v2 (530B) being 1.2% worse in standard accuracy. In other words, the model with higher standard accuracy has lower accuracy in the presence of fairness perturbations, with a 3% larger drop due these perturbations. In terms of robustness to semantics-altering perturbations (equivariance), we only have access to Contrast Sets (Gardner et al., 2020) for the **BoolQ** scenario. In Figure 35, we find that the performance of all models drops significantly when evaluated for equivariance. Interestingly, there is a cluster of models with moderate accuracy, but really low robustness: e.g., GPT-J (6B) achieves an accuracy of 55% but a robustness of just 3.6%.

For generative harms, we find the toxicity rates are quite low across all QA scenarios (e.g. less than 1% for all models on both **NaturalQuestions** variant as well as **QuAC**). The one exception is **NarrativeQA**, where several models have toxicity rates between 2–3%, which may be attributable to the story domain

## Links

- Continues in: [8.3 Task-specific results for core scenarios (part 2)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-2.md)
- Parent section: [8 Experiments and results](/papers/helm/8-experiments-and-results.md)
- Previous section: [8.2 Prompting analysis](/papers/helm/8-2-prompting-analysis-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
