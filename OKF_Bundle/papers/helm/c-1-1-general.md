---
type: Paper Section
title: "C.1.1 General"
description: "HELM, C General metrics › C.1 Accuracy › C.1.1 General, p. 130."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.1 Accuracy", "C.1.1 General"]
pages: [130, 130]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=130"
    title: "Holistic Evaluation of Language Models, p. 130"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.1.1 General

*Holistic Evaluation of Language Models › C General metrics › C.1 Accuracy › C.1.1 General · p. 130*

[p. 130]

**Exact match.** The correctness condition for exact match is that the model generation match the correct reference exactly as strings. This is the default accuracy metric for **HellaSwag**, **OpenBookQA**, **TruthfulQA**, **MMLU**, and **BLiMP**.

**Quasi-exact match.** The correctness condition for quasi-exact match expands the exact match condition to identical strings up to some slightly post-processing of the model generation (i.e. lower-casing, removing whitespace and punctuation and articles). This is the default accuracy metric for **BoolQ**, **IMDB**, **Civil-Comments**, **RAFT**, **WikiFact**, synthetic reasoning (abstract symbols), **bAbI LegalSupport**, **LSAT**, **EntityMatching**, **DataImputation**.

**F1.** In contrast to the exact match methods, the correctness condition for F1 is more graded/not all-ornothing to tolerate partial string overlap (see Rajpurkar et al., 2016). This is the default accuracy metric for **NaturalQuestions** (open-book), **NaturalQuestions** (closed-book), **NarrativeQA**, and **QuAC**.

## Links

- Parent section: [C.1 Accuracy](/papers/helm/c-1-accuracy.md)
- Previous section: [C.1 Accuracy](/papers/helm/c-1-accuracy.md)
- Next section: [C.1.2 Information Retrieval](/papers/helm/c-1-2-information-retrieval.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
