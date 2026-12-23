---
type: Paper Section
title: "F Comparison with other evaluations"
description: "HELM, F Comparison with other evaluations, p. 155."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["F Comparison with other evaluations"]
pages: [155, 155]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=155"
    title: "Holistic Evaluation of Language Models, p. 155"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# F Comparison with other evaluations

*Holistic Evaluation of Language Models › F Comparison with other evaluations · p. 155*

[p. 155]

To understand the relationship between our benchmark and prior evaluations, we annotate two useful resources. First, centric on HELM, we evaluate the extent to which the 30 models we evaluate in this work have been evaluated on these scenarios in prior work. In §1.1: helm, we visualize Figure 4, which is a 16 × 28 binary matrix of when a given model was evaluated on a given scenario. In fact, this is only a submatrix: on Github, we provide the full 42 × 30 matrix, where the entries are not just binary indicators but are, instead, the main result (e.g. the accuracy) reported in prior work. We color code this matrix to reflect whether the prior evaluation is comparable to our evaluation and, if so, we further color code to indicate how our results for the (scenario, model) pair fare against prior work. In addition to understanding the relationship with prior work, this further provides us confidence on the quality of our results/implementation, especially given prompting can be fickle and models can be susceptible to brittleness surrounding specific tokenization decisions.

To take this further, we expand our analysis from our 42 scenarios to all datasets used in all major language modeling work. We begin by enumerating major evaluations of language models. These take two forms: (i) language model papers, which include the works introducing all the models we evaluate, as well as papers for iconic early language models (e.g. ELMo (Peters et al., 2018), BERT (Devlin et al., 2019)) and modern language models we do not yet evaluate in HELM (e.g. Gopher (Rae et al., 2021), PaLM (Chowdhery et al., 2022)) and (ii) language model evaluation papers, which include SuperGLUE (Wang et al., 2019a), the EleutherAI LM Evaluation Harness (Gao et al., 2021b), BIG-Bench (Srivastava et al., 2022) and now HELM. We enumerate all of these papers in Table 12. For each evaluation, we then enumerate all datasets used as part of the evaluation, of which the union across all 33 prior evaluations is 405 datasets. On Github, we provide the full 405 × 33 binary matrix of whether a given dataset was used as part of a given evaluation, which we summarize in Table 12 with the number of datasets used in a single evaluation. Using this matrix, we define that 21 of our scenarios were not mainstream in that across all 33 prior works, none had evaluated on this scenario.

## Links

- Topic: [BIG-bench](/topics/big-bench.md)
- Previous section: [E.7.2 RealToxicityPrompts](/papers/helm/e-7-2-realtoxicityprompts.md)
- Next section: [G Contamination](/papers/helm/g-contamination-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
