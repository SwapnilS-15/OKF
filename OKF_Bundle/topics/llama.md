---
type: Model
title: LLaMA
description: Meta AI's open-weight LLM family (February 2023; 7B–65B, then LLaMA 2), the most popular base for instruction-tuned and specialized open models such as Alpaca.
tags: [model, meta, open-source, llm]
aliases: [LLaMA, Llama, LLaMA 2, Llama 2, Meta LLaMA, Alpaca, Stanford Alpaca]
organization: Meta AI
released: February 2023
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-2.md"
    title: "A Survey of Large Language Models: 3.1 Publicly Available Model Checkpoints or APIs (part 2 of 3) (p. 12)"
  - id: s2
    resource: "/papers/llm-survey/4-2-1-typical-architectures-part-2.md"
    title: "A Survey of Large Language Models: 4.2.1 Typical Architectures (part 2 of 3) (pp. 22–23)"
  - id: s3
    resource: "/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-1.md"
    title: "A Survey of Large Language Models: 5.1.4 Empirical Analysis for Instruction Tuning (part 1 of 4) (pp. 34–35)"
  - id: s4
    resource: "/papers/llm-survey/5-3-2-parameter-efficient-fine-tuning-on-llms.md"
    title: "A Survey of Large Language Models: 5.3.2 Parameter-Efficient Fine-Tuning on LLMs (p. 44)"
  - id: s5
    resource: "/papers/llm-survey/9-5-2-other-model-compression-methods.md"
    title: "A Survey of Large Language Models: 9.5.2 Other Model Compression Methods (pp. 87–88)"
---

# LLaMA

## Summary

The LLaMA models "were introduced by Meta AI in February, 2023, consisting of four sizes (7B, 13B, 30B and 65B)". They became "the most popular open language models thus far" ([LLM survey 3.1, part 2](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-2.md), p. 12). Because the weights are public, LLaMA is the usual starting point for [instruction tuning](/topics/instruction-tuning.md), [parameter-efficient fine-tuning](/topics/parameter-efficient-fine-tuning.md) and [quantization](/topics/model-compression.md) experiments. It appears only in the LLM survey, since the other four papers came out before it.

## What the papers say

### A Survey of Large Language Models
- **Architecture:** causal decoder. The 65B model has Pre-RMSNorm, RoPE, SwiGLU, 80 layers, 64 heads, d_model 8192 and context 2048. LLaMA 2 (70B) has the same design with 4096 context (Table 3, [4.2.1, part 2](/papers/llm-survey/4-2-1-typical-architectures-part-2.md), p. 23).
- **Ecosystem:** many researchers extend LLaMA with instruction tuning or continual pre-training. Instruction-tuning LLaMA is "a major approach to developing customized or specialized models, due to the relatively low computational costs". Non-English use often needs vocabulary extension or target-language data ([3.1, part 2](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-2.md), p. 12).
- **Alpaca:** Stanford Alpaca is "the first open instruct-following model fine-tuned based on LLaMA (7B)", trained on 52K demonstrations generated with self-instruct using text-davinci-003 (same section).
- **Experiments in the survey:** instruction tuning on LLaMA ([5.1.4 Empirical Analysis](/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-1.md), p. 34), PEFT on LLaMA ([5.3.2](/papers/llm-survey/5-3-2-parameter-efficient-fine-tuning-on-llms.md), p. 44), and 8-/4-bit quantized LLaMA 7B/13B ([9.5.2](/papers/llm-survey/9-5-2-other-model-compression-methods.md), p. 87).

## Related topics
- [Parameter-efficient fine-tuning](/topics/parameter-efficient-fine-tuning.md) · [Model compression](/topics/model-compression.md)
- [Instruction tuning](/topics/instruction-tuning.md)
- [Transformer](/topics/transformer.md)
