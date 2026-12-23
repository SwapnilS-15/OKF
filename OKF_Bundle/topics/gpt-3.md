---
type: Model
title: GPT-3
description: OpenAI's 175B-parameter decoder-only language model (2020) that introduced in-context learning and became the base for InstructGPT, Codex and the GPT-3.5 models.
tags: [model, openai, gpt, llm]
aliases: [GPT 3, gpt3, davinci, davinci (175B), GPT-3 175B, Brown et al. 2020]
organization: OpenAI
released: May 2020
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 4 of 6) (pp. 9–10)"
  - id: s2
    resource: "/papers/llm-survey/4-2-1-typical-architectures-part-2.md"
    title: "A Survey of Large Language Models: 4.2.1 Typical Architectures (part 2 of 3) (pp. 22–23)"
  - id: s3
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 3 of 6) (pp. 8–9)"
  - id: s4
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-1.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 1 of 6) (p. 7)"
  - id: s5
    resource: "/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md"
    title: "A Survey of Large Language Models: 3.1 Publicly Available Model Checkpoints or APIs (part 3 of 3) (p. 13)"
  - id: s6
    resource: "/papers/llm-survey/2-1-background-for-llms-part-2.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 2 of 5) (p. 5)"
  - id: s7
    resource: "/papers/foundation-models/1-introduction.md"
    title: "On the Opportunities and Risks of Foundation Models: 1 INTRODUCTION (p. 3)"
  - id: s8
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 3 of 3) (pp. 5–6)"
  - id: s9
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s10
    resource: "/papers/helm/i-models-part-2.md"
    title: "Holistic Evaluation of Language Models: I Models (part 2 of 2) (pp. 159–160)"
  - id: s11
    resource: "/papers/sparks-of-agi/1-introduction-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1 Introduction (part 1 of 3) (p. 4)"
  - id: s12
    resource: "/papers/sparks-of-agi/7-discriminative-capabilities.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 7 Discriminative capabilities (p. 69)"
---

# GPT-3

## Summary

GPT-3 (Brown et al., 2020) scaled the GPT design to **175B parameters**. Its paper "formally introduced the concept of in-context learning (ICL)", using the model zero- or few-shot through prompts ([LLM survey 2.2, part 4](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md), p. 9). The [Foundation Models report](/papers/foundation-models/overview.md) uses it as the textbook example of a [foundation model](/topics/foundation-model.md) and of [emergence](/topics/emergent-abilities.md).

## What the papers say

### A Survey of Large Language Models
- **Architecture:** causal decoder, 175B, 96 layers, 96 heads, d_model 12288, context 2048, Pre-LayerNorm, learned position embeddings, GeLU (Table 3, [4.2.1, part 2](/papers/llm-survey/4-2-1-typical-architectures-part-2.md), p. 23). Trained on 300B tokens, released May 2020 (Table 1, [2.2, part 3](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md)).
- **Lineage:** GPT-1 (2018, "Generative Pre-Training") → GPT-2 (1.5B, WebText) → GPT-3. OpenAI then improved GPT-3 in two ways: **training on code** ([Codex](/topics/codex.md)) and **human alignment** ([InstructGPT](/topics/instructgpt.md)). The results are the **GPT-3.5** models ([2.2, parts 1–5](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-1.md), pp. 7–10).
- **GPT-3.5 series:** base model code-davinci-002, plus text-davinci-002, text-davinci-003 and gpt-3.5-turbo ([3.1, part 3](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md), p. 13).
- **ICL emergence:** strong at 175B but not in GPT-1/2. 3-digit arithmetic emerges at 13B ([2.1, part 2](/papers/llm-survey/2-1-background-for-llms-part-2.md), p. 5).

### Foundation Models report
- "GPT-3 has 175 billion parameters and can be adapted via natural language prompts to do a passable job on a wide range of tasks despite not being trained explicitly to do many of those tasks" ([1 Introduction](/papers/foundation-models/1-introduction.md), p. 3). Compared with GPT-2's 1.5B, its in-context learning was neither trained for nor anticipated ([1.1, part 3](/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md), p. 5).

### HELM
- HELM evaluates GPT-3 base models (e.g. davinci 175B) and the instruction-tuned InstructGPT variants (text-davinci-002 and smaller). Within the GPT-3 family, bigger models are consistently more accurate but cost more ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 7; [I Models](/papers/helm/i-models-part-2.md)).

### Sparks of AGI
- ChatGPT is "a fine-tuned version of (an improved) GPT-3" ([1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md), p. 4). In §7, "GPT-3" means text-davinci-002 ([7 Discriminative capabilities](/papers/sparks-of-agi/7-discriminative-capabilities.md), p. 69).

## Related topics
- [In-context learning](/topics/in-context-learning.md) · [Emergent abilities](/topics/emergent-abilities.md)
- [InstructGPT](/topics/instructgpt.md) · [Codex](/topics/codex.md) · [ChatGPT](/topics/chatgpt.md) · [GPT-4](/topics/gpt-4.md)
