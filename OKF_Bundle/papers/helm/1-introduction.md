---
type: Paper Section
title: "1 Introduction"
description: "HELM, 1 Introduction, pp. 2–3."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction"]
pages: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=2"
    title: "Holistic Evaluation of Language Models, pp. 2–3"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1 Introduction

*Holistic Evaluation of Language Models › 1 Introduction · pp. 2–3*

[p. 2]

Benchmarks orient AI. They encode values and priorities (Ethayarajh & Jurafsky, 2020; Birhane et al., 2022) that specify directions for the AI community to improve upon (Spärck Jones & Galliers, 1995; Spärck Jones, 2005; Kiela et al., 2021; Bowman & Dahl, 2021; Raji et al., 2021). When implemented and interpreted appropriately, they enable the broader community to better understand AI technology and influence its trajectory.

In recent years, the AI technology that has arguably advanced the most is foundation models (Bommasani et al., 2021), headlined by the rise of language models (LMs; Peters et al., 2018; Devlin et al., 2019; Brown et al., 2020; Rae et al., 2021; Chowdhery et al., 2022). At its core, a language model is a box that takes in text and generates text (Figure 1). Despite their simplicity, when these models are trained on broad data at immense scale, they can be adapted (e.g. prompted or fine-tuned) to myriad downstream scenarios. Yet the immense surface of model capabilities, limitations, and risks remains poorly understood. The rapid development, rising impact, and inadequate understanding demand that we benchmark language models holistically.

But what does it mean to benchmark language models holistically? Language models are general-purpose text interfaces that could be applied across a vast expanse of scenarios. And for each scenario, we may have a broad set of desiderata: models should be accurate, robust, fair, efficient, and so on. In fact, the relative importance of these desiderata often will depend not only on the perspective and values one has, but the scenario itself (e.g. inference efficiency might be of greater importance in mobile applications).

We believe holistic evaluation involves three elements:

1. **Broad coverage and recognition of incompleteness.** Given language models’ vast surface of capabilities and risks, we need to evaluate language models over a broad range of scenarios. Broadening the evaluation has been a continuing trend in the NLP community, going from individual datasets such as SQuAD (Rajpurkar et al., 2016) to small collections of datasets such as SuperGLUE (Wang et al., 2019b) to large collections of datasets such as the GPT-3 evaluation suite (Brown et al., 2020), Eleuther AI LM Harness (Gao et al., 2021b), and BIG-Bench (Srivastava et al., 2022). However, it is neither possible to consider all the scenarios nor all the desiderata that (could) pertain to LMs. Therefore, holistic evaluation should provide a top-down taxonomy and make explicit all the major scenarios and metrics that are missing.

2. **Multi-metric measurement.** Societally beneficial systems reflect many values, not just accuracy. Holistic evaluation should represent these plural desiderata, evaluating every desideratum for each scenario considered.

3. **Standardization.** Our object of evaluation is the language model, not a scenario-specific system. Therefore, in order to meaningfully compare different LMs, the strategy for adapting an LM to a scenario should be controlled for. Furthermore, each LM should be evaluated on the same scenarios to the extent possible.

Overall, holistic evaluation builds transparency by assessing language models in their totality. Rather than honing in on a specific aspect, we strive for a fuller characterization of language models to improve scientific understanding and orient societal impact.

[p. 3]

HELM
Previous work
Benchmark        Scenarios        Metrics
Input
Output
Task      What     Who    When
Language
Natural
perturbation
measure
Questions
Natural
Question
XSUM
answering    Wikipedia    Web users
English
Accuracy
Questions
None
Exact Match
●
IMDB
Review
Gender
F1
●
Robustness
IMDB
Women
Movie
Summari
zation        2011
Finnish
MS MARCO
ROUGE
Men
Product
●
Typo
Race
CivilComments
Toxicity
Sentiment
Black
Fairness
Toxicity
News
Chinese
?
●
analysis
White
WikiText-103
Gender
Social
Age
Efficiency
Dialect
WebNLG
Pre-
Twitter
Children
Information
Idealized
retrieval        ?
Swahili
Internet
Reddit
Elderly
ANLI
Denoised
●

Figure 2: The importance of the taxonomy to HELM. Previous language model benchmarks (e.g. SuperGLUE, EleutherAI LM Evaluation Harness, BIG-Bench) are collections of datasets, each with a standard task framing and canonical metric, usually accuracy (left). In comparison, in HELM we take a top-down approach of first explicitly stating what we want to evaluate (i.e. scenarios and metrics) by working through their underlying structure. Given this stated taxonomy, we make deliberate decisions on what subset we implement and evaluate, which makes explicit what we miss (e.g. coverage of languages beyond English).

## Links

- Subsection: [1.1 HELM](/papers/helm/1-1-helm-part-1.md)
- Subsection: [1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md)
- Subsection: [1.3 Contributions](/papers/helm/1-3-contributions.md)
- Previous section: [Abstract](/papers/helm/abstract.md)
- Next section: [1.1 HELM](/papers/helm/1-1-helm-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
