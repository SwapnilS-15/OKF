---
type: Paper Section
title: "E.3.4 Dyck Languages"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.4 Dyck Languages, p. 148."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.4 Dyck Languages"]
pages: [148, 148]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=148"
    title: "Holistic Evaluation of Language Models, p. 148"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.4 Dyck Languages

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.4 Dyck Languages · p. 148*

[p. 148]

**Scenario Description.** As we mentioned in §5.3.1: reasoning-primitives, we designed this task to test the ability of language models to process and encode hierarchical information. Recent studies (Sennhauser & Berwick, 2018; Hao et al., 2018; Skachkova et al., 2018; Suzgun et al., 2019a;b; Hahn, 2020; Bhattamishra et al., 2020; Hewitt et al., 2020; Ebrahimi et al., 2020; Merrill, 2021, inter alia) have considered different variants of Dyck languages to investigate to what extend language models can emulate (deterministic) pushdown automata. For our intents and purposes, we formulated this task as a conditional-generation task, wherein we predict the sequence of closing parentheses of a D3 word without its last few closing parenthesis.

**Data.** We generated the data in the style of Suzgun et al. (2019b). The input-output pairs are similar to those found in BIG-Bench (Srivastava et al., 2022) for D4. No additional pre-processing or data-augmentation was done.

## Links

- Previous section: [E.3.2 Synthetic Reasoning (Natural)](/papers/helm/e-3-2-synthetic-reasoning-natural.md)
- Next section: [E.3.5 GSM8K](/papers/helm/e-3-5-gsm8k.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
