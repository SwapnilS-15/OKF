---
type: Model
title: BERT
description: Google's 2018 bidirectional Transformer pre-trained with masked language modeling; it established the "pre-train then fine-tune" paradigm and, per the Foundation Models report, began the era of foundation models.
tags: [model, google, pre-trained-lm, nlp]
aliases: [BERT, Devlin et al. 2019, masked language model, RoBERTa]
organization: Google
released: 2018
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 2 of 3) (pp. 4–5)"
  - id: s2
    resource: "/papers/foundation-models/1-introduction.md"
    title: "On the Opportunities and Risks of Foundation Models: 1 INTRODUCTION (p. 3)"
  - id: s3
    resource: "/papers/foundation-models/4-1-modeling.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.1 Modeling (p. 74)"
  - id: s4
    resource: "/papers/llm-survey/1-introduction-part-1.md"
    title: "A Survey of Large Language Models: 1 INTRODUCTION (part 1 of 4) (pp. 1–2)"
  - id: s5
    resource: "/papers/llm-survey/abstract.md"
    title: "A Survey of Large Language Models: Abstract (p. 1)"
  - id: s6
    resource: "/papers/helm/g-contamination-part-1.md"
    title: "Holistic Evaluation of Language Models: G Contamination (part 1 of 2) (pp. 155–156)"
---

# BERT

## Summary

BERT (Devlin et al., 2019) pre-trains a **bidirectional** Transformer on unlabeled text with **masked language modelling**: predict a missing word from its context ([Foundation Models report 1.1, part 2](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md), p. 4). The [Foundation Models report](/papers/foundation-models/overview.md) calls the arrival of BERT a "sociological inflection point". The [LLM survey](/papers/llm-survey/overview.md) treats it as the model that set the "pre-training and fine-tuning" paradigm of pre-trained language models (PLMs).

## What the papers say

### Foundation Models report
- One of the three example foundation models, with GPT-3 and CLIP ([1 Introduction](/papers/foundation-models/1-introduction.md), p. 3).
- After 2019, "using BERT has become the norm". "The acceptance that a single model could be useful for such a wide range of tasks marks the beginning of the era of foundation models". Almost all state-of-the-art NLP models are now adapted from a few models such as BERT, RoBERTa, BART and T5 ([1.1, part 2](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md), p. 5). See [homogenization](/topics/homogenization.md).
- BERT "shine[s] at a wide spectrum of language understanding tasks", from classification and entailment to QA and reading comprehension ([4.1 Modeling](/papers/foundation-models/4-1-modeling.md), p. 74).

### A Survey of Large Language Models
- BERT pre-trains bidirectional LMs "with specially designed pre-training tasks on large-scale unlabeled corpora". Its context-aware representations "largely raised the performance bar of NLP tasks" and set up the pre-train-then-fine-tune paradigm ([1 Introduction](/papers/llm-survey/1-introduction-part-1.md), p. 2).
- BERT is the survey's example of a *small-scale* PLM without the special abilities (e.g. [in-context learning](/topics/in-context-learning.md)) that LLMs show ([Abstract](/papers/llm-survey/abstract.md), p. 1).

### HELM
- BERT is listed among models with documented contamination evidence in prior work, but HELM evaluates generative LMs, not BERT ([G Contamination](/papers/helm/g-contamination-part-1.md), p. 156).

## Related topics
- [Self-supervised pre-training](/topics/self-supervised-pretraining.md) · [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- [Foundation model](/topics/foundation-model.md) · [Transformer](/topics/transformer.md)
- [Large language model](/topics/large-language-model.md)
