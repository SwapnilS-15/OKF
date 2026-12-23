---
type: Method
title: Scaling laws
description: Power-law relationships between language-model loss and model size, data size and training compute (KM/Kaplan and Chinchilla laws), used to plan compute-optimal training.
tags: [scaling, training, llm, theory]
aliases: [scaling law, KM scaling law, Kaplan scaling law, Chinchilla scaling law, compute-optimal training, power law]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-1-background-for-llms-part-1.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 1 of 5) (pp. 4–5)"
  - id: s2
    resource: "/papers/llm-survey/2-1-background-for-llms-part-4.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 4 of 5) (pp. 6–7)"
  - id: s3
    resource: "/papers/llm-survey/2-1-background-for-llms-part-2.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 2 of 5) (p. 5)"
  - id: s4
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/3-1-loss-prediction.md"
    title: "GPT-4 Technical Report: 3.1 Loss Prediction (p. 2)"
  - id: s6
    resource: "/papers/helm/1-2-empirical-findings-part-4.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 4 of 4) (pp. 9–10)"
  - id: s7
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 1 of 3) (pp. 3–4)"
  - id: s8
    resource: "/papers/foundation-models/4-1-2-scalability.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.1.2 Scalability. (pp. 76–77)"
---

# Scaling laws

## Summary

Scaling laws describe how a language model's loss falls predictably, as a power law, as **model size (N)**, **data size (D)** and **training compute (C)** grow. The [LLM survey](/papers/llm-survey/overview.md) presents the two representative laws, **KM** (Kaplan et al., OpenAI, 2020) and **Chinchilla** (Hoffmann et al., Google DeepMind), and their practical use ([2.1 Background for LLMs](/papers/llm-survey/2-1-background-for-llms-part-1.md), pp. 4–5). The [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md) applied the idea to a single training run ([predictable scaling](/topics/predictable-scaling.md)).

## What the papers say

### A Survey of Large Language Models
- **KM scaling law:** separate power laws of loss in N, D and C, fitted on 22M–23B tokens and 768 to 1.5B non-embedding parameters. Loss splits into an *irreducible* part (entropy of the true data) and a *reducible* part ([2.1 Background](/papers/llm-survey/2-1-background-for-llms-part-1.md), p. 4).
- **Chinchilla scaling law:** fitted on models from 70M to 16B parameters and 5B to 500B tokens, with L(N, D) = E + A/N^α + B/D^β (E = 1.69, A = 406.4, B = 410.7, α = 0.34, β = 0.28). Under C ≈ 6ND it gives the compute-optimal split between model and data size (p. 4).
- **Key disagreement:** for more compute, KM favours spending more on model size than on data, while Chinchilla says the two should grow in equal proportion (p. 5). For example, Chinchilla (more tokens) beats Gopher (bigger model) on the same compute ([2.1, key techniques](/papers/llm-survey/2-1-background-for-llms-part-4.md), p. 6).
- **Uses:** *predictable scaling* (estimate big-model performance from small proxies, tune data mixtures, catch training problems early) and *task-level predictability*, i.e. how loss improvements turn into task performance, which is harder ([2.1, part 2](/papers/llm-survey/2-1-background-for-llms-part-2.md), p. 5).
- **Scaling laws vs. emergent abilities:** scaling laws describe smooth, predictable improvement with diminishing returns, while [emergent abilities](/topics/emergent-abilities.md) are sudden and unpredictable. The two views can disagree ([2.1, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 6).

### GPT-4 Technical Report
- GPT-4's final loss was predicted with a power law with an irreducible loss term, fitted on runs using up to 10,000× less compute ([3.1 Loss Prediction](/papers/gpt-4-technical-report/3-1-loss-prediction.md), p. 2). See [predictable scaling](/topics/predictable-scaling.md).

### HELM
- Within a model family, scale reliably predicts accuracy, but across all models no scenario is well predicted by scale. All models that win head-to-head accuracy comparisons well above chance have at least 50B parameters ([1.2 Empirical findings, part 4](/papers/helm/1-2-empirical-findings-part-4.md), p. 10).
- Upstream perplexity (bits-per-byte on The Pile) is a poor predictor of downstream accuracy across model families (same section).

### Foundation Models report
- "Transfer learning is what makes foundation models possible, but scale is what makes them powerful." Scale came from better hardware, the Transformer and more data ([1.1 Emergence and homogenization](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md), p. 4). The report covers scalability as a modelling property in [4.1.2 Scalability](/papers/foundation-models/4-1-2-scalability.md) (p. 76).

## Related topics
- [Predictable scaling](/topics/predictable-scaling.md)
- [Emergent abilities](/topics/emergent-abilities.md)
- [Large language model](/topics/large-language-model.md)
- [Efficiency](/topics/efficiency.md)
