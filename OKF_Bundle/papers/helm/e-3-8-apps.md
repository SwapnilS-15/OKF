---
type: Paper Section
title: "E.3.8 APPS"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.8 APPS, p. 149."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.8 APPS"]
pages: [149, 149]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=149"
    title: "Holistic Evaluation of Language Models, p. 149"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.8 APPS

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.8 APPS · p. 149*

[p. 149]

**Scenario Description. APPS** is a benchmark for measuring the ability of language models trained on source code to complete coding competition style problems(Hendrycks et al., 2021b). The benchmark contains a large collection of Python programming problems. Each instance in the dataset contains a textual description of the coding problem, a list of test cases to verify the correctness of solutions, and (potentially) several reference code solutions. The goal for a machine learning model is then to produce source code given the textual descriptions to pass all given test cases.

**Data.** The APPS dataset is scraped from various coding challenge websites including AtCoder, CodeChef, Codeforces, Codewars, HackerRank, Kattis, and LeetCode. We refer the reader to their paper for more details(Hendrycks et al., 2021b).

**Pre-processing.** We mostly follow the same pre-processing steps as in the original paper. To sample solutions, we use a temperature of 0.2, as this was suggested to be the “optimal” temperature for pass@1 evaluation byChen et al. (2021). We heuristically use stop tokens ”’, –-, “"”, and \n\n\n terminate generation, and enforce a hard stop when the completion exceeds 600 tokens. To improve performance, we perform in-context learning with 2 randomly sampled training instances from the original training set. To further prevent models from generating code in other programming languages (recall all problems are in Python), we use a prompt of the format “\nQUESTION:\n” + question + “\n” + starter\_code + “\n” + answer\_type + “\nANSWER in Python code:\n”; this last step is slightly different from the construction given by the original authors.

**Data Resources.** The dataset can be accessed at [https://github.com/hendrycks/apps](https://github.com/hendrycks/apps).

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Previous section: [E.3.7 HumanEval](/papers/helm/e-3-7-humaneval.md)
- Next section: [E.3.9 LegalSupport](/papers/helm/e-3-9-legalsupport.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
