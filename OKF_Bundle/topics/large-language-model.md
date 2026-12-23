---
type: Concept
title: Large language model (LLM)
description: Transformer language models with tens or hundreds of billions of parameters trained on massive text, which show abilities (like in-context learning) that smaller pre-trained models lack.
tags: [concept, llm, language-models]
aliases: [LLM, LLMs, large language models, language model, LM, PLM, pre-trained language model]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-1-background-for-llms-part-1.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 1 of 5) (pp. 4–5)"
  - id: s2
    resource: "/papers/llm-survey/abstract.md"
    title: "A Survey of Large Language Models: Abstract (p. 1)"
  - id: s3
    resource: "/papers/helm/abstract.md"
    title: "Holistic Evaluation of Language Models: Abstract (pp. 1–2)"
  - id: s4
    resource: "/papers/llm-survey/1-introduction-part-1.md"
    title: "A Survey of Large Language Models: 1 INTRODUCTION (part 1 of 4) (pp. 1–2)"
  - id: s5
    resource: "/papers/llm-survey/2-1-background-for-llms-part-4.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 4 of 5) (pp. 6–7)"
  - id: s6
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-1.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 1 of 6) (p. 7)"
  - id: s7
    resource: "/papers/sparks-of-agi/1-introduction-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1 Introduction (part 1 of 3) (p. 4)"
  - id: s8
    resource: "/papers/foundation-models/2-1-2-impact-of-foundation-models-on-nlp-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.1.2 Impact of foundation models on NLP. (part 1 of 2) (pp. 22–24)"
  - id: s9
    resource: "/papers/helm/6-models-part-1.md"
    title: "Holistic Evaluation of Language Models: 6 Models (part 1 of 3) (pp. 43–44)"
---

# Large language model (LLM)

## Summary

The [LLM survey](/papers/llm-survey/overview.md) defines LLMs as "Transformer language models that contain hundreds of billions (or more) of parameters, which are trained on massive text data", e.g. GPT-3, PaLM, Galactica and LLaMA. In practice the survey mainly covers models above 10B ([2.1 Background for LLMs](/papers/llm-survey/2-1-background-for-llms-part-1.md), p. 4). The term was coined to separate these models from smaller pre-trained LMs like BERT, because at large scale they show [emergent abilities](/topics/emergent-abilities.md) ([Abstract](/papers/llm-survey/abstract.md), p. 1). HELM defines a language model by its interface: it takes text (a prompt) and generates text (a completion) probabilistically ([Abstract and Figure 1](/papers/helm/abstract.md), p. 2).

## What the papers say

### A Survey of Large Language Models
- **Four stages of language modelling** ([1 Introduction](/papers/llm-survey/1-introduction-part-1.md), p. 1):
  1. **Statistical LMs** (1990s): n-gram models under the Markov assumption. Data sparsity is handled by smoothing such as backoff and Good–Turing.
  2. **Neural LMs:** MLPs and RNNs with distributed word representations (e.g. word2vec).
  3. **Pre-trained LMs:** ELMo, BERT, GPT-1/2, using pre-training + fine-tuning on Transformers.
  4. **LLMs:** scaled-up PLMs (GPT-3/4, ChatGPT, Claude) that act as general-purpose task solvers through prompting.
- **What makes them work:** scaling, distributed training, ability eliciting (prompting, ICL, CoT, instruction tuning), alignment tuning and tool use ([2.1, key techniques](/papers/llm-survey/2-1-background-for-llms-part-4.md), pp. 6–7).
- **Evolution of the GPT series** from GPT-1 to GPT-4 is traced in [2.2](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-1.md) (pp. 7–11).

### Sparks of AGI
- LLMs "are based on the Transformer architecture and trained on massive corpora of web-text data, using at its core a self-supervised objective of predicting the next word" ([1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md), p. 4).

### Foundation Models report
- LLMs are the most prominent kind of [foundation model](/topics/foundation-model.md). The report's language section covers how they changed NLP ([2.1.2 Impact of foundation models on NLP](/papers/foundation-models/2-1-2-impact-of-foundation-models-on-nlp-part-1.md), p. 22).

### HELM
- Evaluates 30 LMs from many organizations, both open and closed ([6 Models](/papers/helm/6-models-part-1.md), p. 43).

## Related topics
- [Transformer](/topics/transformer.md) · [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- [Scaling laws](/topics/scaling-laws.md) · [Emergent abilities](/topics/emergent-abilities.md)
- [Foundation model](/topics/foundation-model.md)
- Models: [GPT-3](/topics/gpt-3.md), [GPT-4](/topics/gpt-4.md), [ChatGPT](/topics/chatgpt.md), [PaLM](/topics/palm.md), [LLaMA](/topics/llama.md), [BERT](/topics/bert.md)
