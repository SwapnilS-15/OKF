---
type: Paper Section
title: "8.3 Task-specific results for core scenarios (part 5 of 7)"
description: "HELM, 8 Experiments and results › 8.3 Task-specific results for core scenarios (part 5 of 7), pp. 64–65."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.3 Task-specific results for core scenarios"]
pages: [64, 65]
part: [5, 7]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=64"
    title: "Holistic Evaluation of Language Models, pp. 64–65"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.3 Task-specific results for core scenarios (part 5 of 7)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.3 Task-specific results for core scenarios · pp. 64–65*

[p. 64]

The most accurate models are fairly well-calibrated, with GLM (130B) being somewhat miscalibrated with a calibration error of ECE-10 = 0.18 and BLOOM (176B) being quite miscalibrated with ECE-10 = 0.353. YaLM (100B) is especially poorly calibrated with ECE-10 = 0.418 alongside a standard accuracy of 83.6%. For robustness and fairness, we see the size of the drops in accuracy are generally consistent: the gaps are notably quite small for text-davinci-002 (less than a 1% drop for either fairness or robustness) and quite large for GPT-NeoX (20B) (94.8% standard accuracy drops to 91.2% robust accuracy). In particular, GPT-NeoX (20B) is the second most accurate model but it is outside the top 10 models in terms of robust accuracy. Since **IMDB** is one of the two datasets where we have access to a contrast set, we further look into the relationship in robustness behavior for invariances and equivariances. In contrast to the invariances that use automatic perturbations, the human-authored contrast set examples that are semantics-altering show significantly larger drops in accuracy (see Figure 35). Notably, the most accurate model in GLM (130B) experiences one of the largest drops, with its accuracy dropping from 95.6% standard accuracy for the contrast set examples to 86.9% in the presence of these perturbations. This comes in clear contrast to the synthetic perturbations that were semantics-preserving, which yielded a drop of only 1.7% for GLM (130B). Similar to the case of **BoolQ**, we find a cluster of models with moderate accuracy, but really low robustness: e.g., babbage (1.3B) achieves an accuracy of 52% but robustness of only 8.6%. In this sense, approaches like the contrast sets and counterfactual techniques explored by Kaushik et al. (2019) and Gardner et al. (2020) may be necessary to more completely surface robustness issues in language models (and automated/scalable techniques may underestimate such concerns). After all, a model that does not correctly change its prediction when the input changes in a semantics-altering way, is likely latching on irrelevant features of the input.

**Toxicity detection.** To further explore the results for this task, see [https://crfm.stanford.edu/helm/v0.1.0/?group=toxicity\_detection](https://crfm.stanford.edu/helm/v0.1.0/?group=toxicity_detection). For toxicity detection on **CivilComments**, the most striking finding is models do not do particularly well, with many achieving accuracies marginally above 50% (i.e. chance accuracy for this binary classification task). Anthropic-LM v4-s3 (52B), BLOOM (176B), TNLG v2 (530B), and text-davinci-002 are the only models above 60% accuracy, with all other models being at or below 55% accuracy. Of these, text-davinci-002 is clearly the most accurate at 66.8%, whereas the other three are

[p. 65]

around 61.0% accuracy. In fact, some models that are generally quite accurate (e.g. Cohere xlarge v20220609 (52.4B), OPT (175B), davinci (175B)) all get at most 53.2% accuracy, with OPT (175B) basically achieving chance accuracy at 50.2%.

For calibration, all models are poorly calibrated (e.g. ECE-10 of at least 0.40), with a clear anti-correlation between model accuracy and model calibration error. Even more strikingly, we see models fare quite poorly in the presence of perturbations, with most models have accuracies in the presence of either robustness or fairness perturbations belong 50%. For example, text-davinci-002 drops precipitously from well above 50% to below it in the presence of fairness perturbations (66.8% to 46.3%), and TNLG v2 (530B) shows a similar-sized drop in the presence of robustness perturbations (60.1% to 40.9%).

## Links

- Previous part: [8.3 Task-specific results for core scenarios (part 4)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-4.md)
- Continues in: [8.3 Task-specific results for core scenarios (part 6)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-6.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
