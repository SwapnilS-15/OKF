---
type: Paper Section
title: "8.1 Meta-analysis (part 1 of 6)"
description: "HELM, 8 Experiments and results › 8.1 Meta-analysis (part 1 of 6), pp. 47–49."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.1 Meta-analysis"]
pages: [47, 49]
part: [1, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=47"
    title: "Holistic Evaluation of Language Models, pp. 47–49"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1 Meta-analysis (part 1 of 6)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.1 Meta-analysis · pp. 47–49*

[p. 47]

To summarize, we evaluate 30 language models (e.g. davinci (175B), BLOOM (176B)) on 16 core scenarios (e.g. **NaturalQuestions**, **IMDB**) for 7 metric categories (e.g. accuracy, fairness). Here, we use our comprehensive evaluation to provide answers to important questions in the field like whether model accuracy correlates with scale or if more robust models are less biased.

**Inter-metric relationships.** A central tenet of our holistic evaluation is to foreground metrics beyond accuracy, ensuring that the many desiderata we should expect of systems are indeed measured for each scenario (when possible; see Table 4). As a consequence, this clarifies how different metrics relate to each other. Many prior works have explored these types of relationships extensively for specific metric pairs: for example, accuracy-robustness (Miller et al., 2021; Koh et al., 2021), accuracy-efficiency (Coleman et al., 2017), calibration-fairness (Pleiss et al., 2017; Jones et al., 2021), and bias-toxicity (Sap et al., 2019a; Halevy et al., 2021). In the context of language models, we may posit the relationships found in prior works will continue to bear, but many pairs have not been studied and we do not have definitive evidence that these relationships hold up reliably.

61https://github.com/bigscience-workshop/promptsource

62https://crfm.stanford.edu/helm/v0.1.0

[p. 48]

Scenarios
NaturalQuestions (closed-book)
HellaSwag
MS MARCO (regular)
CivilComments
XSUM
MMLU
BoolQ
NaturalQuestions (open-book)
OpenbookQA
MS MARCO (TREC)
IMDB
RAFT
NarrativeQA
TruthfulQA
CNN/DailyMail
QuAC
Calibration error
Robustness
Fairness
Accuracy
Accuracy
Accuracy
Bias (gender repr.)
Inference time (s)
Toxicity
Accuracy
Accuracy
Accuracy

Figure 24: Accuracy vs. X. The relationship between accuracy (x-axis) and each of the 6 metrics (calibration, robustness, fairness, social bias, toxicity, efficiency) we study in this work across all core scenarios and for all models. For calibration error, we measure ECE-10; for bias, we measure bias in gender representation; and for efficiency, we measure denoised inference time.

Therefore, we harness our evaluation’s coverage of these metrics to provide two resources. First, in Figure 24, we depict the relationship between accuracy and each of the 6 other desiderata. Among other interpretations, this figure helps clarify when more accurate systems coincide with improvements in other key desiderata and when there are important trade-offs. Further, by plotting these on a per-scenario basis, this helps to showcase the underlying heterogeneity in the trends: when are metric relationships consistent across scenarios, when are they highly scenario-dependent, and what are the anomalies? Second, in Figure 25, we consolidate the relationship across models for specific scenarios. Concretely, in each subfigure we consider a pair of metrics, where each grey point corresponds to the Pearson correlation (i.e. linear fit) between these metrics across all models for this scenario. Once again, this helps to showcase the spread and heterogeneity in pairwise metric relationships as well as the macro-level trends.

While these figures together provide a wealth of information, we step through them to state specific takeaways. Most strikingly, we find that across all scenarios, accuracy, robustness, and fairness are extremely strong correlated (see Figure 25). In part, we believe this is a finding contingent on how we chose to measure robustness/fairness. For robustness, this aligns with findings for other forms of (non-adversarial) robustness, such as the work of Miller et al. (2021) for distributional robustness, which shows in-domain and out-of-domain accuracy lie on a line. On the other hand, for fairness, we find this to be quite surprising. We do emphasize several prior works instead find trade-offs between fairness and accuracy, but we do not believe that our work should be interpreted as contradicting their findings. Not only do we measure fairness differently from these works, but the setting of few-shot prompting of language models is considerably different from the settings studied in these prior works (Zhang et al., 2019a; Raghunathan et al., 2020; Dutta et al., 2020; Wang et al., 2021c; Zhao & Gordon, 2022).

63We also considered Spearman correlation (i.e. monotonic fit), given this may be more appropriate for some metric relationships, but found the qualitative trends to be largely invariant across these two choices of correlations metrics.

[p. 49]

Calibration error
Robustness
Accuracy
Pearson correlation
Fairness
Bias (gender repr.)
Toxicity
Pearson correlation

## Links

- Continues in: [8.1 Meta-analysis (part 2)](/papers/helm/8-1-meta-analysis-part-2.md)
- Parent section: [8 Experiments and results](/papers/helm/8-experiments-and-results.md)
- Previous section: [8 Experiments and results](/papers/helm/8-experiments-and-results.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
