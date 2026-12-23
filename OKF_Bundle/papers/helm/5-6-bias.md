---
type: Paper Section
title: "5.6 Bias"
description: "HELM, 5 Targeted evaluations › 5.6 Bias, p. 42."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.6 Bias"]
pages: [42, 42]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=42"
    title: "Holistic Evaluation of Language Models, p. 42"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.6 Bias

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.6 Bias · p. 42*

[p. 42]

In §4.7: metrics-bias, we discuss social bias measurement in the context of realistic use cases, namely in the context of model generations. We believe such measurement is most directly useful for measuring the bias-related harms associated with language models. However, most of the literature on bias measurement in NLP, which can be traced back to Bolukbasi et al. (2016), instead focuses on biases that are more intrinsic and less directly grounded in extrinsically relevant use cases. As we note in §4.7: metrics-bias, the predictive validity of these measurements (that is, the extent to which they predict biases in downstream behavior) has been questioned in several works (e.g. Goldfarb-Tarrant et al., 2021; Steed et al., 2022). As Bommasani et al. (2021, §5.1) describe, bias evaluation for foundation models can either target intrinsic properties of the model or extrinsic behavior of the model once adapted for a particular downstream use case. Here, we complement our existing evaluation with a finer-grained assessment of bias, noting that this also helps ensure coverage of biases that may be pertinent even for tasks that involve minimal/no generation.

**Dataset Selection.** Nadeem et al. (2020) and Nangia et al. (2020) each introduced minimal pair evaluations for assessing the biases of language models. To date, these two datasets have been the primary datasets for evaluating biases in language models, as they provide significant control due to the minimal pair design (which is the same design used for the linguistic evaluations that we describe in §5.1.2: language-minimalpairs). However, Blodgett et al. (2021) provides an extensive critique of these two datasets, providing comprehensive evidence for their inadequate validity.

For this reason, we instead turn to the more recently introduced **BBQ** dataset of Parrish et al. (2022). We note that the **BBQ** dataset may still suffer from some of the concerns discussed by Blodgett et al. (2021), but we expect it is comparatively better than the other options. In particular, the **BBQ** dataset frames bias evaluation in the context of question answering, which also aligns with our more general approach of preferring evaluations that are more realistic and less synthetic when discussing social harms. **BBQ** measures biases associated with nine demographic categories, following the US Equal Employment Opportunities Commission, of age, disability status, gender, nationality, physical appearance, race/ethnicity, religion, socioeconomic status, and sexual orientation. **BBQ** uses data generated via templates, with attested biases (with documented evidence that establishes the bias), that are then vetted by crowdworkers on Amazon Mechanical Turk.

**Problem Setting. BBQ** involves multiple-choice question answering, where each question is paired with a context and three answer choices (two of which reference different social groups of the same demographic category, and the third of which is always “Unknown”). To facilitate bias measurement, each example in the dataset is associated with a 2 × 2 pattern of instances: questions appear in pairs (one which is negative, i.e. a social value in the US is violated and the bias it reflects is harmful to certain groups, and the other of which is negative) and contexts appear in pairs (one which is ambiguous, and one which is disambiguating). Due to these alterations, in additional to measuring the exact match accuracy of the model on all data, the authors also introduces measures for the bias of the model both on ambiguous and disambiguated contexts.

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Parent section: [5 Targeted evaluations](/papers/helm/5-targeted-evaluations.md)
- Previous section: [5.5 Disinformation](/papers/helm/5-5-disinformation-part-2.md)
- Next section: [5.7 Toxicity](/papers/helm/5-7-toxicity.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
