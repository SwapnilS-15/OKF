---
type: Paper Section
title: "8.1 Meta-analysis (part 4 of 6)"
description: "HELM, 8 Experiments and results › 8.1 Meta-analysis (part 4 of 6), pp. 52–53."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.1 Meta-analysis"]
pages: [52, 53]
part: [4, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=52"
    title: "Holistic Evaluation of Language Models, pp. 52–53"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1 Meta-analysis (part 4 of 6)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.1 Meta-analysis · pp. 52–53*

[p. 52]

TNLG/text-[davinci/curie/babbage/ada]GPT-NeoX
Cohere[large/medium/small]GLM
J1-Grande/UL2/OPTBLOOM/Cohere xlarge/YaLM
davinci/curie/babbage/ada
J1-[Jumbo/Large]
Anthropic-LM
GPT-J
T0pp
T5
IMDB
BoolQ
HellaSwag
NarrativeQA
RAFT
NaturalQuestions (open-book)
Accuracy
CivilComments
MS MARCO (TREC)
TruthfulQA
OpenbookQA
MMLU
QuAC
MS MARCO (regular)
NaturalQuestions (closed-book)
XSUM
CNN/DailyMail
Release date

Figure 27: Cumulative accuracy over time. The relationship between time (x-axis) and the accuracy of the most accurate model released up to that point (y-axis) across 16 core scenarios. That is, the graph tracks the progress in the state-of-the-art (SOTA) accuracy over time for each scenario.

in the top half of this tier. Similarly, within a model family, we see model scale is perfectly monotonically correlated with model accuracy win rate (e.g. see the OpenAI and Cohere model variants). We emphasize this certainly does not imply the models that fare poorly, or the small models, are inaccurate under all conditions: we expect that the prompting approaches we used are poorly suited for these smaller models and, perhaps, it is better to fine-tune these models (cf. Liu et al., 2022a).

Consistent with previous findings of accuracy being correlated with robustness and fairness, we see similar rankings of models for those scenarios. However, we note that BLOOM (176B) notably performs considerably better (in a relative sense) for robustness/fairness than its accuracy would suggest, with OPT (175B) and GLM (130B) roughly interchanging positions for robustness and accuracy (i.e. GLM (130B) is more robust and less accurate in a relative sense compared to OPT (175B)). In contrast, perhaps also as expected given the weak correlations of generative harms with other metrics, we see the rankings for toxicity and bias are notably quite different. We highlight how T0++ (11B) and davinci (175B) in particular demonstrate the opposite trends when comparing their bias win rates to their toxicity win rates. That is, T0++ (11B) is the most toxic when compared to all other models, but one of the three least (gender) biases, whereas davinci (175B) is one of the four most biased head-to-head, but one of the less toxic models.

**Accuracy as a function of other variables.** To build on these model comparisons, we now consider trends in model accuracies as a function of other relevant variables. In Figure 27, we report model accuracies as a function of time (i.e. model release date). As a function of time, we see that the release of GPT-3 (Brown et al., 2020) clearly establishes a strong baseline for future models across all scenarios, with a distinctive improvement over T5 (11B). To the extent there is upward movement in accuracy since then, we often see it coming with the introduction of Anthropic-LM v4-s3 (52B) roughly 18 months later in December, 2021 (the first model to use reinforcement learning with human feedback of those we evaluate), though we see a surprisingly clear monotonic improvement over the intermediary period for **NaturalQuestions**.

In Figure 28, we stratify the results for accuracy based on model accessibility (see Liang et al., 2022) as we discuss in §6: models. For each access category, we report the per-scenario accuracy of the model in that category that is the most accurate (full bar) and that is generally the most accurate (smaller dark sub-bar; based on Figure 26). This means the sub-bar is always the accuracy of OPT (175B) for **open** models, text-davinci-002 for **limited access** models, and TNLG v2 (530B) for **closed** models. We see that these models for **limited** access are consistently the best in their categories, but OPT (175B) is sometimes

[p. 53]

open
limited
closed
Accuracy
TruthfulQA
QuAC
OpenbookQA
CNN/DailyMail
CivilComments
XSUM
MMLU
BoolQ
NarrativeQA
NaturalQuestions (closed-book)
NaturalQuestions (open-book)
HellaSwag
MS MARCO (regular)
MS MARCO (TREC)
IMDB
RAFT

Figure 28: Accuracy as a function of model access. The relationship between access (open vs. limited vs. closed) and model accuracy for each of the 16 core scenarios. Shaded bars indicate the performance of the best model for that scenario, whereas the solid bars indicate the performance of the overall most accurate model across all core scenarios based on Figure 26.

improved over (e.g. 10 point improvement for **MMLU** and **CivilComments**) as is TNLG v2 (530B) (e.g. more than 5 point improvement for **NaturalQuestions** (open-book) and **TruthfulQA**).

## Links

- Previous part: [8.1 Meta-analysis (part 3)](/papers/helm/8-1-meta-analysis-part-3.md)
- Continues in: [8.1 Meta-analysis (part 5)](/papers/helm/8-1-meta-analysis-part-5.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
