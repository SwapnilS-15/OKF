---
type: Model
title: PaLM
description: Google's 540B-parameter decoder-only language model (2022), a reference point in the LLM survey for scaling, chain-of-thought and instruction tuning (Flan-PaLM, Med-PaLM).
tags: [model, google, llm]
aliases: [PaLM 540B, Pathways Language Model, Flan-PaLM, U-PaLM, Med-PaLM]
organization: Google
released: April 2022
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-1-background-for-llms-part-4.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 4 of 5) (pp. 6–7)"
  - id: s2
    resource: "/papers/llm-survey/4-2-1-typical-architectures-part-2.md"
    title: "A Survey of Large Language Models: 4.2.1 Typical Architectures (part 2 of 3) (pp. 22–23)"
  - id: s3
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 3 of 6) (pp. 8–9)"
  - id: s4
    resource: "/papers/llm-survey/4-1-1-data-source-part-1.md"
    title: "A Survey of Large Language Models: 4.1.1 Data Source (part 1 of 2) (pp. 17–18)"
  - id: s5
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s6
    resource: "/papers/llm-survey/4-2-1-typical-architectures-part-1.md"
    title: "A Survey of Large Language Models: 4.2.1 Typical Architectures (part 1 of 3) (p. 22)"
  - id: s7
    resource: "/papers/llm-survey/5-1-3-the-effect-of-instruction-tuning.md"
    title: "A Survey of Large Language Models: 5.1.3 The Effect of Instruction Tuning (pp. 33–34)"
  - id: s8
    resource: "/papers/sparks-of-agi/abstract.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: Abstract (p. 1)"
  - id: s9
    resource: "/papers/sparks-of-agi/1-2-organization-of-our-demonstration-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1.2 Organization of our demonstration (part 1 of 4) (pp. 8–9)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-3.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 3 of 3) (pp. 7–8)"
  - id: s11
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s12
    resource: "/papers/helm/10-4-missing-models.md"
    title: "Holistic Evaluation of Language Models: 10.4 Missing models (p. 80)"
---

# PaLM

## Summary

PaLM is Google's **540B**-parameter causal-decoder language model. The [LLM survey](/papers/llm-survey/overview.md) uses it, with GPT-3, as a model that "explored the scaling limits" ([2.1, key techniques](/papers/llm-survey/2-1-background-for-llms-part-4.md), p. 6). Many of the survey's examples of [emergent abilities](/topics/emergent-abilities.md) come from PaLM tested at 8B, 62B and 540B.

## What the papers say

### A Survey of Large Language Models
- **Architecture:** 540B, 118 layers, 48 heads, d_model 18432, RoPE position embeddings, SwiGLU activation, Pre-LayerNorm, no biases (Table 3, [4.2.1, part 2](/papers/llm-survey/4-2-1-typical-architectures-part-2.md), p. 23).
- **Training:** released April 2022, 780B tokens, 6144 TPU v4 (Table 1, [2.2, part 3](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md)). Its pre-training data covers 122 languages ([4.1.1 Data Source](/papers/llm-survey/4-1-1-data-source-part-1.md), p. 17).
- **Emergence examples:** [chain-of-thought](/topics/chain-of-thought-prompting.md) helps PaLM above about 60B, and more clearly above 100B. Instruction tuning needs about 62B for broad gains on MMLU, BBH, TyDiQA and MGSM ([2.1, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), pp. 5–6).
- **Derivatives:** U-PaLM (prefix decoder) and instruction-tuned Flan-PaLM ([4.2.1](/papers/llm-survey/4-2-1-typical-architectures-part-1.md), p. 22). Med-PaLM was built from Flan-PaLM on medical data and reaches "performance levels comparable to those of expert clinicians" ([5.1.3](/papers/llm-survey/5-1-3-the-effect-of-instruction-tuning.md), p. 34).

### Sparks of AGI
- PaLM is named, with ChatGPT, as part of the new cohort of LLMs showing more general intelligence ([Abstract](/papers/sparks-of-agi/abstract.md), p. 1). Prior work on PaLM showed emerging human-level ability in mathematics and medicine ([1.2](/papers/sparks-of-agi/1-2-organization-of-our-demonstration-part-1.md), p. 9).

### GPT-4 Technical Report
- PaLM (English) is a baseline in the multilingual MMLU chart, where GPT-4 beats the English state of the art in most languages ([4 Capabilities, part 3](/papers/gpt-4-technical-report/4-capabilities-part-3.md), p. 8).

### HELM
- PaLM was **not** evaluated. HELM lists it among non-open models it expects to be quite accurate ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 6; [10.4 Missing models](/papers/helm/10-4-missing-models.md), p. 80).

## Related topics
- [Scaling laws](/topics/scaling-laws.md) · [Emergent abilities](/topics/emergent-abilities.md)
- [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md) · [Instruction tuning](/topics/instruction-tuning.md)
- [Transformer](/topics/transformer.md)
