---
type: Paper Section
title: "E.3.7 HumanEval"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.7 HumanEval, p. 149."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.7 HumanEval"]
pages: [149, 149]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=149"
    title: "Holistic Evaluation of Language Models, p. 149"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.7 HumanEval

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.7 HumanEval · p. 149*

[p. 149]

**Scenario Description. HumanEval** (Chen et al., 2021) is a reasoning scenario that features handwritten programming problems. As an example, an input for **HumanEval** looks like: def return1():\n, with the desired output: return 1. In general, for this scenario, inputs will include a function signature and optionally a docstring, and outputs will contain the body of the function. Accuracy for this scenario is measured using pass@k and correctness rate.

**Data.** Chen et al. (2021) created the dataset manually with 164 test examples.

**Pre-processing.** No special pre-processing is performed beyond tokenization.

**Data Resources.** The dataset can be accessed at [https://www.github.com/openai/human-eval](https://www.github.com/openai/human-eval).

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Topic: [HumanEval](/topics/humaneval.md)
- Previous section: [E.3.6 MATH](/papers/helm/e-3-6-math.md)
- Next section: [E.3.8 APPS](/papers/helm/e-3-8-apps.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
