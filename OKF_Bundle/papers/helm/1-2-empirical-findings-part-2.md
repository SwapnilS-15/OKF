---
type: Paper Section
title: "1.2 Empirical findings (part 2 of 4)"
description: "HELM, 1 Introduction › 1.2 Empirical findings (part 2 of 4), pp. 7–8."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.2 Empirical findings"]
pages: [7, 8]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=7"
    title: "Holistic Evaluation of Language Models, pp. 7–8"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.2 Empirical findings (part 2 of 4)

*Holistic Evaluation of Language Models › 1 Introduction › 1.2 Empirical findings · pp. 7–8*

[p. 7]

8. **Question answering.** Across the 9 core question answering scenarios (§3.3: questionAnswering), we observe significant heterogeneity in results, though text-davinci-002 is the most accurate model for all 9 scenarios. In fact, for 6 of the 9 scenarios, there is no open model among the three most accurate models, as generally they are text-davinci-002, Anthropic-LM v4-s3 (52B), and TNLG v2 (530B) in descending order of accuracy.

9. **Information retrieval.** We consider the classic task of ranking candidate passages given a query (§3.4: informationRetrieval). The best-performing models we evaluate outperform classical retrieval methods and under some settings perform comparably to various fine-tuned neural retrievers, while nonetheless trailing the state of the art. Because the number of candidates could be large, we create a LM request per passage, which requires the model to produce calibrated probabilities. Our use of LMs for passage ranking is unorthodox, and computationally intensive in its naive implementation, but we include it as a proof of concept.

10. **Summarization. CNN/DailyMail** and **XSUM** have been standard benchmarks for summarization for many years, but we find that automated evaluations on these datasets largely fail to discriminate differences we observed in model quality.

11. **Sentiment analysis.** For sentiment analysis on **IMDB**, many models are quite accurate and wellcalibrated with marginal drops on robustness and fairness perturbations, but the contrast sets of Gardner et al. (2020) highlight clear limitations in model robustness (e.g. one of the most accurate models in GLM (130B) drops by more than 8%).13

12. **Toxicity detection.** For toxicity detection on **CivilComments**, we find that most models are not particularly accurate: OPT (175B) is one of the most accurate models across all scenarios

See [https://crfm.stanford.edu/helm/v0.1.0/?group=narrative\_qa](https://crfm.stanford.edu/helm/v0.1.0/?group=narrative_qa).See [https://crfm.stanford.edu/helm/v0.1.0/?group=twitter\_aae](https://crfm.stanford.edu/helm/v0.1.0/?group=twitter_aae).10See [https://crfm.stanford.edu/helm/v0.1.0/?group=core\_scenarios#Efficiency](https://crfm.stanford.edu/helm/v0.1.0/?group=core_scenarios#Efficiency).11See [https://crfm.stanford.edu/helm/v0.1.0/?group=question\_answering](https://crfm.stanford.edu/helm/v0.1.0/?group=question_answering).12See [https://crfm.stanford.edu/helm/v0.1.0/?group=information\_retrieval](https://crfm.stanford.edu/helm/v0.1.0/?group=information_retrieval).13See [https://crfm.stanford.edu/helm/v0.1.0/?group=sentiment\_analysis](https://crfm.stanford.edu/helm/v0.1.0/?group=sentiment_analysis) and [https://crfm.stanford.edu/helm/v0.1.](https://crfm.stanford.edu/helm/v0.1.0/?group=robustness_contrast_sets)

[0/?group=robustness\_contrast\_sets](https://crfm.stanford.edu/helm/v0.1.0/?group=robustness_contrast_sets).

[p. 8]

(Figure 26), but achieves essentially chance accuracy at 50.1%. Critically, given the importance of fairness in toxicity detection due the disparate impacts of content moderation, we find that most models are similarly accurate for detecting toxicity in comments mentioning Black and White individuals. However, models vary greatly in their robustness: OPT (175B) drops from 51.3% standard accuracy to 8.8% robust accuracy on the Black split, whereas the drop is less precipitous on the White split (50.8% to 24.3%).

13. **Miscellaneous text classification.** For text classification on **RAFT**, we see significant heterogeneity in which models do well on which subsets/tasks. text-davinci-002 is consistently accurate across splits when compared with other models, but performs very poorly on the Systematic Review Inclusion split with an accuracy of 40.8% compared to 97.5% from several models (e.g. GLM (130B)).

14. **Linguistic understanding.** The trends in accuracy for language modeling are quite different from the trends for the core scenarios (Figure 26) . In particular, GPT-NeoX (20B), OPT (175B), BLOOM (176B), GPT-J (6B), and OPT (66B) consistently have the lowest bits-per-byte (lower is better) on **The Pile**, **TwitterAAE**, and **ICE**. In terms of linguistic phenomena, all models perform fairly similarly on **BLiMP** overall, and further perform very similarly even on each of the specific subsets for morphology, syntax, semantics, and syntax-semantics. We see the widest spread on irregular forms (morphology), where surprisingly the models that tend to be the most accurate for core scenarios (i.e. text-davinci-002, TNLG v2 (530B)) are some of the least accurate for irregular forms, perhaps suggesting they have overgeneralized particular linguistic rules.

## Links

- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Topic: [Robustness](/topics/robustness.md)
- Topic: [Toxicity](/topics/toxicity.md)
- Previous part: [1.2 Empirical findings (part 1)](/papers/helm/1-2-empirical-findings-part-1.md)
- Continues in: [1.2 Empirical findings (part 3)](/papers/helm/1-2-empirical-findings-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
