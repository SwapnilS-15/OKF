---
type: Paper Section
title: "E.3.6 MATH"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.6 MATH, pp. 148–149."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.6 MATH"]
pages: [148, 149]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=148"
    title: "Holistic Evaluation of Language Models, pp. 148–149"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.6 MATH

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.6 MATH · pp. 148–149*

[p. 148]

**Scenario Description. MATH** (Hendrycks et al., 2021d) is a dataset of real mathematics contest problems expressed in natural language and LATEX(using Asymptote for figures). Solutions follow the same format and answers are boxed numbers (possibly real, decimal, or fractional). The contest problems are classified into difficulty levels from 1 (easiest) to 5 (hardest) and span the following topics: number theory, intermediate algebra, algebra, prealgebra, geometry, counting and probability, precalculus. The standard number of in-context examples is 8, following the official dataset.

We provide a flag, use\_chain\_of\_thought, which includes the solution when on.

[p. 149]

An example input with 0 in-context examples, where use\_chain\_of\_thought is off, may be: Given a mathematics problem, determine the answer. Simplify your answer as much as possible. ### Problem: What is \$\ dbinom{n}{n}\$ for any positive integer \$n\$? Answer: \$. The

expected output is 1\$.

**Data.** The data comes from the **MATH** dataset (Hendrycks et al., 2021d).

**Pre-processing.** We use the same pre-processing code as in the official repository for the dataset, with one exception. Due to the preprocessor implementation, our formatter includes an extra ### following the instructions and preceding the first in-context learning example.

When the use\_chain\_of\_thought setting is turned on, all instances include the solution. The answer is always pre-processed to remove the boxed LaTeX environment, leaving only the value inside LaTeX dollar sign delimiters. The evaluation code matches the official repository implementation as well.

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Previous section: [E.3.5 GSM8K](/papers/helm/e-3-5-gsm8k.md)
- Next section: [E.3.7 HumanEval](/papers/helm/e-3-7-humaneval.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
