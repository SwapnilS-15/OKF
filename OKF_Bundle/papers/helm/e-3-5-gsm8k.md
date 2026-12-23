---
type: Paper Section
title: "E.3.5 GSM8K"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.5 GSM8K, p. 148."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.5 GSM8K"]
pages: [148, 148]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=148"
    title: "Holistic Evaluation of Language Models, p. 148"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.5 GSM8K

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.5 GSM8K · p. 148*

[p. 148]

**Scenario Description. GSM8K** (Cobbe et al., 2021) is a mathematical reasoning scenario that features grade-school-level math word problems. For example, one input-output pair in the train set is: “Natalia sold clips to 48 of her friends in April, and then she sold half as many clips in May. How many clips did Natalia sell altogether in April and May?” ⇒ “Natalia sold 48/2 = «48/2=24»24 clips in May. Natalia sold 48+24 = «48+24=72»72 clips altogether in April and May. The answer is 72”.

In general, for this scenario, inputs will be math word problems consisting of several sentences and outputs will be step-by-step solutions to those problems requiring 2-8 calculations in the standard solution. We format the prompts similarly to Wei et al. (2022c). Although some implementations add a calculator for the text between “«” and “»’ which automatically evaluates the computation for the language model (e.g. “«2+2=5»” becomes “«2+2=4»”), we allow the models to solve the arithmetic problems themselves and measure accuracy based on exact match.

**Data.** Cobbe et al. (2021) created the dataset by asking workers contracted through Surge AI to come up with math word problems, and then asked other contractors to solve those problems. If the proposed answer and derived answer matched, then the problem would be added to the dataset. The train-test splits for the dataset are 7500-1000 problems.

**Pre-processing.** No special pre-processing is performed.

**Data Resources.** We access the dataset at [https://github.com/openai/grade-school-math](https://github.com/openai/grade-school-math). Although a datasheet is not provided by the authors, the dataset has a partial datasheet available at [https://huggingface.co/datasets/gsm8k](https://huggingface.co/datasets/gsm8k).

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Previous section: [E.3.4 Dyck Languages](/papers/helm/e-3-4-dyck-languages.md)
- Next section: [E.3.6 MATH](/papers/helm/e-3-6-math.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
