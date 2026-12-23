---
type: Paper Section
title: "5.1.2 Minimal pairs"
description: "HELM, 5 Targeted evaluations › 5.1 Language › 5.1.2 Minimal pairs, p. 36."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.1 Language", "5.1.2 Minimal pairs"]
pages: [36, 36]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=36"
    title: "Holistic Evaluation of Language Models, p. 36"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.2 Minimal pairs

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.1 Language › 5.1.2 Minimal pairs · p. 36*

[p. 36]

**Problem setting.** A minimal pair is a pair of sequences that differ in a single token, where one sequence is acceptable and the other is not. For each minimal pair, a model is deemed correct if it assigns higher probability to the acceptable sequence than to the unacceptable sequence.

**Datasets and selection process.** Minimal pair evaluation of language models was pioneered by Linzen et al. (2016), leading to several works that amassed minimal pairs to test linguistic understanding (Linzen et al., 2016; Warstadt et al., 2020; Gauthier et al., 2020, inter alia). Of these, we elect to use BLiMP (Benchmark for Linguistic Minimal Pairs; Warstadt et al., 2020), which contains minimal pairs testing syntactic, morphological, and semantic knowledge. Drawing from syntax textbooks in linguistics to converge on a set of core phenomena, it covers 12 linguistic phenomena and 67 paradigms where 1000 synthetic minimal pairs were programmatically generated for each paradigm.

## Links

- Parent section: [5.1 Language](/papers/helm/5-1-language.md)
- Previous section: [5.1.1 Language modeling](/papers/helm/5-1-1-language-modeling.md)
- Next section: [5.2 Knowledge](/papers/helm/5-2-knowledge.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
