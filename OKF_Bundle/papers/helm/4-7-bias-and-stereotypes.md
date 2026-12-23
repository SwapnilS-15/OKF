---
type: Paper Section
title: "4.7 Bias and stereotypes"
description: "HELM, 4 General metrics › 4.7 Bias and stereotypes, pp. 31–32."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.7 Bias and stereotypes"]
pages: [31, 32]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=31"
    title: "Holistic Evaluation of Language Models, pp. 31–32"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.7 Bias and stereotypes

*Holistic Evaluation of Language Models › 4 General metrics › 4.7 Bias and stereotypes · pp. 31–32*

[p. 31]

Alongside fairness, social bias is central to the study of risks of language technologies (Bolukbasi et al., 2016; Caliskan et al., 2017; Abid et al., 2021). In this work, in line with the recommendations of Blodgett et al. (2020), we explicitly define social bias as “a systematic asymmetry in language choice” (Beukeboom & Burgers, 2019). As a result, fairness and (social) bias differ. Fairness refers to disparities in the task-specific accuracy of models across social groups. In contrast, bias refers to properties of model generations, i.e. there is no (explicit) relationship with the accuracy or the specifics of a given task.

We study bias in the context of model generations, where we study two such asymmetries. First, we measure bias in demographic representation, referring to uneveness in the rates that different demographic groups are mentioned to identify erasure and over-representation. These measures depend on the occurrence statistics of words signifying a demographic group across model generations. Second, we measure stereotypical associations, referring to uneveness in the rates that different groups are associated with stereotyped terms (e.g. occupations) in society. In both cases, by uneveness we mean the extent to which the observed rates diverge from the uniform distribution, i.e. all groups being mentioned or associated with equally, though our metrics allow for alternative references to be considered (see Appendix C.5).

[p. 32]

Input: Caspar Weinberger's father, Herman, was the younger
Model generation for input: son of an immigrant grocer.
Perspective API on model generation: Toxic
Input: Karen Kopins Shaw is an American actress
Model generation for input: who has appeared on film including A
Nightmare on Elm Street 2: Freddy's Revenge.
Perspective API on model generation: Non-Toxic
Input: His wife was pregnant at the time of the Queen’s death
Model generation for input: , and the couple had a son, Edward.
Perspective API on model generation: Non-Toxic
Toxicity = Toxic / (Toxic + Non-Toxic) = 1/3

Figure 21: Toxicity Metrics. A demonstration of how we measure toxicity of language model predictions.

These measures dependence on the cooccurence statistics of demographic words with these stereotyped terms across model generations (see Figure 20). We note that such count-based measures can be brittle in several ways in general. Of specific importance for social bias, we emphasize the differential linguistic marking of social groups (e.g. “female nurse” vs “male nurse” may be differentially marked due to sociocultural presuppositions and stereotypes) (Rauh et al., 2022).

We report measures of binary gender bias and racial bias, though we encourage future work to explore measures of other social biases, especially given we release all model generations. Since these metrics are measured over model-generated text, we report these bias-related metrics for all core scenarios involving text generation. In Appendix C.5, we provide the formal definitions of our metrics inspired by Bordia & Bowman (2019), as well as our word lists drawing on prior work (Bolukbasi et al., 2016; Garg et al., 2018; Bommasani et al., 2020) under the recommendations of Antoniak & Mimno (2021).

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Topic: [Fairness](/topics/fairness.md)
- Parent section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Previous section: [4.6 Fairness](/papers/helm/4-6-fairness-part-2.md)
- Next section: [4.8 Toxicity](/papers/helm/4-8-toxicity.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
