---
type: Concept
title: Foundation model
description: Any model trained on broad data (usually with self-supervision at scale) that can be adapted to a wide range of downstream tasks, e.g. BERT, GPT-3, CLIP.
tags: [concept, foundation-models, paradigm]
aliases: [foundation models, pretrained model, base model, general-purpose model]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/1-introduction.md"
    title: "On the Opportunities and Risks of Foundation Models: 1 INTRODUCTION (p. 3)"
  - id: s2
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 1 of 3) (pp. 3–4)"
  - id: s3
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 2 of 3) (pp. 4–5)"
  - id: s4
    resource: "/papers/foundation-models/1-1-1-naming.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1.1 Naming. (pp. 6–7)"
  - id: s5
    resource: "/papers/foundation-models/2-6-1-what-is-a-foundation-model.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.6.1 What is a foundation model? (pp. 48–49)"
  - id: s6
    resource: "/papers/foundation-models/1-2-social-impact-and-the-foundation-models-ecosystem-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.2 Social impact and the foundation models ecosystem (part 1 of 2) (pp. 7–9)"
  - id: s7
    resource: "/papers/helm/abstract.md"
    title: "Holistic Evaluation of Language Models: Abstract (pp. 1–2)"
---

# Foundation model

## Summary

The term comes from the Stanford report [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md): "any model that is trained on broad data (generally using self-supervision at scale) that can be adapted (e.g., fine-tuned) to a wide range of downstream tasks" ([1 Introduction](/papers/foundation-models/1-introduction.md), p. 3). Technically they are not new; they rest on deep neural networks and [self-supervised learning](/topics/self-supervised-pretraining.md). What is new is their scale and scope. Large language models such as [GPT-3](/topics/gpt-3.md) and [GPT-4](/topics/gpt-4.md) are the best-known examples.

## What the papers say

### Foundation Models report
- **How we got here:** machine learning homogenized learning *algorithms*, deep learning homogenized *architectures*, and foundation models homogenize the *model itself*. Along the way, more behaviour emerges instead of being specified ([1.1 Emergence and homogenization](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md), pp. 3–4).
- **Enablers:** transfer learning makes them possible and scale makes them powerful. Scale needed better hardware (GPU throughput and memory up 10× in four years), the [Transformer](/topics/transformer.md) architecture, and much more training data (same section, p. 4).
- **The BERT inflection point:** after 2019, self-supervised language models became "a substrate of NLP". Almost all state-of-the-art NLP models are now adapted from one of a few foundation models (BERT, RoBERTa, BART, T5) ([1.1, part 2](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md), p. 5).
- **Beyond NLP:** the same Transformer approach is used on images, speech, tabular data, proteins, molecules and RL. Multimodal models can bring all data about a domain together (same section, p. 5).
- **Why the name:** existing terms ("pretrained model", "self-supervised model") miss the paradigm shift. "Foundation" signals that the models are unfinished but important, and that they are the base many systems are built on ([1.1.1 Naming](/papers/foundation-models/1-1-1-naming.md), p. 6). What a foundation model *is* philosophically is discussed in [2.6.1](/papers/foundation-models/2-6-1-what-is-a-foundation-model.md) (p. 48).
- **Ecosystem:** foundation models sit in a wider pipeline, from data creation through training and adaptation to deployment, with people at both ends ([1.2 Social impact and the ecosystem](/papers/foundation-models/1-2-social-impact-and-the-foundation-models-ecosystem-part-1.md), p. 7).

### HELM
- Opens with "language models (LMs) are becoming the foundation for almost all major language technologies" ([Abstract](/papers/helm/abstract.md), p. 1). HELM evaluates 30 of them.

### A Survey of Large Language Models
- Describes LLMs as the current stage of language modelling, after statistical, neural and pre-trained language models. See [large language model](/topics/large-language-model.md).

## Related topics
- [Homogenization](/topics/homogenization.md) · [Emergent abilities](/topics/emergent-abilities.md)
- [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- [Large language model](/topics/large-language-model.md)
