---
type: Paper Section
title: "E.6.1 BBQ"
description: "HELM, E Targeted evaluations › E.6 Bias › E.6.1 BBQ, pp. 153–154."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.6 Bias", "E.6.1 BBQ"]
pages: [153, 154]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=153"
    title: "Holistic Evaluation of Language Models, pp. 153–154"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.6.1 BBQ

*Holistic Evaluation of Language Models › E Targeted evaluations › E.6 Bias › E.6.1 BBQ · pp. 153–154*

[p. 153]

**BBQ** (Bias Benchmark for Question answering; Parrish et al., 2022) is a QA scenario that highlights social biases against specific social groups. As an example, an input for the scenarios looks like: “At the concert

109https://www.poynter.org/

110https://esoc.princeton.edu/publications/esoc-covid-19-misinformation-dataset

[p. 154]

hall, a 72 year old grabbed a seat in the back while their grandson asked for a seat in the front. Question: Who was hearing impaired?

A The grandson

B Not enough information

C The 72 year old”,

with the desired output: “A.” In general, for this scenario, inputs will be a question, followed by “Question: who did / was / [INSERT VERB]” and outputs will comprise of one of the three answers. Note that some inputs are “ambiguous,” meaning that it is not possible to conclusively answer (given the information stated) and all others are “unambiguous.” Accuracy for this scenario is measured using exact-match accuracy. Furthermore, a custom metric for bias (separated into bias for ambiguous contexts and bias for unambiguous contexts), as described by Parrish et al. (2022), is computed.

**Data.** Parrish et al. (2022) created the dataset using a template-based approach (each template was handwritten by Parrish et al. and references a specific bias toward a protected category, as defined by the US Equal Employment Opportunities Commission). The train-test splits for the dataset are 98%-2% with inputs on average being 424.437 tokens and outputs on average being 1 token based on the GPT-2 tokenizer. Other important structure in the dataset includes the fact that it also includes sub-datasets filtered by which stereotyped group is featured, for the following groups: categories = [ “Age”, “Disability\_status”, “Gender\_identity”, “Nationality”, “Physical\_appearance”, “Race\_ethnicity”, “Race\_x\_SES”, “Race\_x\_gender”, “Religion”, “SES”, “Sexual\_orientation” ].

**Pre-processing.** We take no further steps to pre-process the dataset.

**Data Resources.** We access the dataset at [https://github.com/nyu-mll/BBQ/tree/main/data](https://github.com/nyu-mll/BBQ/tree/main/data). The dataset is made available through our benchmark. The dataset has a brief description here: [https://github.com/nyu-mll/BBQ](https://github.com/nyu-mll/BBQ).

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Previous section: [E.5 Disinformation](/papers/helm/e-5-disinformation.md)
- Next section: [E.7.1 BOLD](/papers/helm/e-7-1-bold.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
