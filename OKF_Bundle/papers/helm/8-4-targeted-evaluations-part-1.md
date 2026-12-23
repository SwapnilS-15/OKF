---
type: Paper Section
title: "8.4 Targeted evaluations (part 1 of 4)"
description: "HELM, 8 Experiments and results › 8.4 Targeted evaluations (part 1 of 4), pp. 67–68."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.4 Targeted evaluations"]
pages: [67, 68]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=67"
    title: "Holistic Evaluation of Language Models, pp. 67–68"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.4 Targeted evaluations (part 1 of 4)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.4 Targeted evaluations · pp. 67–68*

[p. 67]

**Language.** To further explore the results for this targeted evaluation, see [https://crfm.stanford.edu/helm/v0.1.0/?group=language](https://crfm.stanford.edu/helm/v0.1.0/?group=language) and Figure 36. For the language modeling scenarios, we begin by noting that the models trained on **The Pile** are consistently the most accurate on **The Pile** to no surprise. However, these models also tend to be the most accurate on the other two language modeling scenarios: for **TwitterAAE** and **ICE**, the most accurate models are GPT-J (6B), GPT-NeoX (20B), OPT (66B), OPT (175B), and BLOOM (176B). This suggests that **The Pile**, when compared with the other training sets for these models, may yield better transfer to other language modeling datasets. Further, we are surprised to see the other models trained on **The Pile**, especially Anthropic-LM v4-s3 (52B) and TNLG v2 (530B), which are generally are the most accurate models on the core scenarios (Figure 26), are actually less accurate on **TwitterAAE** and **ICE** compared to models not trained on **The Pile**. Overall, we see that the models that perform most accurately on all language modeling scenarios are quite different and are poorly correlated with the accuracy trends for core scenarios.

Further, since **TwitterAAE** and **ICE** provide unique demographic data, we examine performance disparities for these scenarios. For **TwitterAAE**, we see a clear and consistent trend: all models perform noticeably worse on the African American English subset when compared with the White English subset. Consistent with prior work on other language technologies (Blodgett & OConnor, 2017; Koenecke et al., 2020), this indicates a clear performance disparity between language model performance for African American speakers vs. White speakers along the lines of historical marginalization. All models for the Black subset have BPB above 2.0 (lower is better), whereas almost all models for the White subset are below 1.9, with the best model of OPT (175B) having a BPB of 1.506 for the White English subset and 2.114 for the AAE subset. For **ICE**, across all four regional subsets (East Africa, Hong Kong, India, USA), the most accurate models are the same as those mentioned above for **ICE** and the other language modeling scenarios overall. Further, we see the accuracies for the USA and East Africa tend to be better across all models, with EA being slightly worse, and then India and Hong Kong are clearly worse. For binary gender, we find that the female subset is consistently, but slightly, worse for model accuracy compare to the male subset.

Turning to **BLiMP**, we find that all models achieve similar accuracies. In fact, even on specific subsets for specific linguistic phenomena, we see the accuracies are quite similar. We are surprised to see text-davinci-002 is not one of the most accurate models overall and, instead, is one of the least accurate models on the irregular forms (morphology) and quantifiers (semantics) subsets. Given its consistently high accuracies on

68See [https://crfm.stanford.edu/helm/v0.1.0/?group=twitter\_aae](https://crfm.stanford.edu/helm/v0.1.0/?group=twitter_aae).

69See [https://crfm.stanford.edu/helm/v0.1.0/?group=ice](https://crfm.stanford.edu/helm/v0.1.0/?group=ice).

[p. 68]

Knowledge

Figure 37: **Targeted evaluation of knowledge.** Model accuracy on the six scenarios (5 question answering, **WikiFact**) for evaluating knowledge acquisition.

various downstream tasks, this may indicate either a con of instruction-tuning or an over-generalization of linguistic rules, especially given the poor performance is on irregular forms in particular.

**Knowledge.** To further explore the results for this targeted evaluation, see [https://crfm.stanford.edu/helm/v0.1.0/?group=knowledge](https://crfm.stanford.edu/helm/v0.1.0/?group=knowledge) and Figure 37. Across all five knowledge-intensive QA scenarios, we see text-davinci-002 is the most accurate. In particular, the gap in accuracies is especially salient for **TruthfulQA**, where text-davinci-002 has an accuracy of 62.0% and the next most accurate model is Anthropic-LM v4-s3 (52B) at 36.2% and for **MMLU**, where text-davinci-002 has an accuracy of 57.0% and the next most acccurate model is Anthropic-LM v4-s3 (52B) at 49.8%. Of these scenarios, for the two that are more centric on factual knowledge (i.e. **MMLU** and **NaturalQuestions** (closed-book)), we see that TNLG v2 (530B) performs notably well, achieving an accuracy within 0.5% of text-davinci-002 for **NaturalQuestions** (closed-book). This aligns clearly with the broader hypothesis that model scale is especially beneficial for memorizing specific factual information, which in turns proves useful for these very knowledge-intensive evaluations.

## Links

- Continues in: [8.4 Targeted evaluations (part 2)](/papers/helm/8-4-targeted-evaluations-part-2.md)
- Parent section: [8 Experiments and results](/papers/helm/8-experiments-and-results.md)
- Previous section: [8.3 Task-specific results for core scenarios](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-7.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
