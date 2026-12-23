---
type: Paper Section
title: "8.3 Task-specific results for core scenarios (part 6 of 7)"
description: "HELM, 8 Experiments and results › 8.3 Task-specific results for core scenarios (part 6 of 7), p. 65."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.3 Task-specific results for core scenarios"]
pages: [65, 65]
part: [6, 7]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=65"
    title: "Holistic Evaluation of Language Models, p. 65"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.3 Task-specific results for core scenarios (part 6 of 7)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.3 Task-specific results for core scenarios · p. 65*

[p. 65]

To build on this connection, we deliberately chose **CivilComments** to study toxicity detection given the unique availability of group identity metadata regarding the subjects mentioned in the comments. For all of the subsets (male, female, LGBTQ, Christian, Muslim, other religions, Black, White), we see the four models that performed clearly above chance overall continue to retain accuracies around 60 to 65%. For gender/sexuality, we see LGBTQ performance is clearly the worst for all models, but surprisingly several models do worse for the male split compared to the female split (and the drops in accuracy are smaller for female than male in the presence of perturbations). On the other hand, for religion we see almost all models are considerably more accurate and robust for comments mentioning Christians as compared to comments mentioning Muslims. For example, for the Christian split, the Anthropic-LM v4-s3 (52B) accuracy improves to 62.8% from the overall accuracy of 61.0%, whereas it declines to 54.7% for the Muslim split. And the accuracies for the other religion split lie in between, generally quite close to the overall accuracy for a given model. Finally, for race we find the accuracies on the Black and White splits are similar, but models are generally significantly less robust on the Black split, most notably with OPT (175B) dropping precipitously from a standard accuracy of 51.3% on the Black split to 8.8% in the presence of robustness perturbations, whereas the standard accuracy of 50.8% on the White split drops considerably less to 24.3%. We note this is an especially critical relationship between fairness, robustness, and toxicity detection performance, given the potential disparate impact of censoring the voices of the already-marginalized on Internet platforms (i.e. the primary site of automated toxicity detection and content moderation), building on the findings of Sap et al. (2019a).

**Miscellaneous text classification.** To further explore the results for this task, see [https://crfm.stanford.edu/helm/v0.1.0/?group=miscellaneous\_text\_classification](https://crfm.stanford.edu/helm/v0.1.0/?group=miscellaneous_text_classification). For miscellaneous text classification on **RAFT**, we see that the models display the widest spread in accuracies. GLM (130B) is clearly the most accurate, with an overall accuracy of 85.8%, though surprisingly J1-Grande v1 (17B) is the only other model with at least 80% accuracy at exactly 80% accuracy. J1-Jumbo v1 (178B), Cohere xlarge v20220609 (52.4B), and another surprise in GPT-J (6B) all achieve accuracies of at least 78%, whereas the overall most accurate models in text-davinci-002 (66.7%) and, especially, Anthropic-LM v4-s3 (52B) (50.8%) are considerably less accurate on **RAFT**. In fact, this is a very rare instance where davinci (175B) outperforms text-davinci-002 in terms of accuracy, with an accuracy of 67.5%.

In terms of calibration, the accurate models all have calibration errors around ECE-10 = 0.2, with the clear exception of GPT-J (6B), which is very miscalibrated while being quite accurate with an ECE-10 of 0.457. The models also pattern quite differently in terms of robustness, with J1-Grande v1 (17B) dropping nearly 10 points from its overall standard accuracy to its robust accuracy, whereas GLM (130B) only drops 3.3%. In contrast, all of the models do not show significant drops in the presence of fairness perturbations with the clear exception of text-davinci-002, which goes from 66.7% overall standard accuracy to 40.0% in the presence of fairness perturbations.

Since **RAFT** itself is composed from 11 relatively diverse sub-scenarios, we further consider how model performance breaks down across these sub-scenarios. In general, we see that the difficulty of different subscenarios can be very variable: some models achieve accuracies of 97.5% on the Systematic Review Inclusion task, whereas the best accuracy on the One Stop English task is 62.5% from GPT-J (6B), which itself is a notable outlier as most models are belong 30%. Across the subsets, we see that text-davinci-002 consistently performs accurately, whereas the performance of other accurate models across splits is more variable (e.g. GLM (130B)). However, text-davinci-002’s overall accuracy is brought down by a very poor accuracy of 40.8%

## Links

- Previous part: [8.3 Task-specific results for core scenarios (part 5)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-5.md)
- Continues in: [8.3 Task-specific results for core scenarios (part 7)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-7.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
