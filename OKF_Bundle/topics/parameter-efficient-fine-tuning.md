---
type: Method
title: Parameter-efficient fine-tuning (PEFT)
description: Adapting an LLM by training only a small number of parameters (adapters, prefix tuning, prompt tuning, LoRA) while the main weights stay frozen; QLoRA adds 4-bit quantization.
tags: [method, fine-tuning, efficiency, post-training]
aliases: [PEFT, LoRA, QLoRA, adapter tuning, prefix tuning, prompt tuning, soft prompts, low-rank adaptation, low-storage adaptation]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/5-3-1-parameter-efficient-fine-tuning-methods-part-1.md"
    title: "A Survey of Large Language Models: 5.3.1 Parameter-Efficient Fine-Tuning Methods (part 1 of 2) (p. 43)"
  - id: s2
    resource: "/papers/llm-survey/9-5-1-quantization-methods-part-2.md"
    title: "A Survey of Large Language Models: 9.5.1 Quantization Methods (part 2 of 3) (pp. 86–87)"
  - id: s3
    resource: "/papers/llm-survey/5-3-2-parameter-efficient-fine-tuning-on-llms.md"
    title: "A Survey of Large Language Models: 5.3.2 Parameter-Efficient Fine-Tuning on LLMs (p. 44)"
  - id: s4
    resource: "/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.3.1 Methods for foundation model adaptation. (part 1 of 2) (pp. 85–86)"
---

# Parameter-efficient fine-tuning (PEFT)

## Summary

PEFT "aims to reduce the number of trainable parameters while retaining a good performance as possible". The [LLM survey](/papers/llm-survey/overview.md) reviews four methods for Transformers: **adapter tuning, prefix tuning, prompt tuning and LoRA** ([5.3.1 PEFT Methods](/papers/llm-survey/5-3-1-parameter-efficient-fine-tuning-methods-part-1.md), p. 43). The [Foundation Models report](/papers/foundation-models/overview.md) calls the same family **low-storage adaptation**.

## What the papers say

### A Survey of Large Language Models
- **Adapter tuning:** small bottleneck modules (compress → non-linearity → expand) are inserted into each Transformer layer, after attention and after the feed-forward layer (serially or in parallel). Only the adapters are trained ([5.3.1](/papers/llm-survey/5-3-1-parameter-efficient-fine-tuning-methods-part-1.md), p. 43).
- **Prefix tuning:** trainable continuous "prefix" vectors (virtual tokens) are prepended at every layer. An MLP reparameterization keeps training stable. P-tuning v2 is similar.
- **Prompt tuning:** trainable soft-prompt vectors are added at the input layer only.
- **LoRA:** freeze W and learn the update as a low-rank product, ΔW = A·Bᵀ with rank k ≪ min(m, n). This saves a lot of memory and storage (e.g. VRAM). You keep one base model plus small task-specific matrices.
- **QLoRA:** adds small 16-bit tunable adapters to a 4-bit quantized model, combining LoRA with quantization ([9.5.1 Quantization Methods, part 2](/papers/llm-survey/9-5-1-quantization-methods-part-2.md), p. 87). See [model compression](/topics/model-compression.md).
- **PEFT on LLMs** (e.g. on LLaMA) is in [5.3.2](/papers/llm-survey/5-3-2-parameter-efficient-fine-tuning-on-llms.md) (p. 44).

### Foundation Models report
- **Low-storage adaptation** freezes most of the model and learns a few task-specific parameters: final layer, bias vectors, low-rank residuals, masks, soft prompts, or interleaved MLP adapters. These methods "seem to trade off parameter efficiency and performance" but sometimes perform comparably to full fine-tuning ([4.3.1](/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-1.md), p. 86).

## Related topics
- [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- [Instruction tuning](/topics/instruction-tuning.md)
- [Model compression](/topics/model-compression.md)
- [LLaMA](/topics/llama.md)
