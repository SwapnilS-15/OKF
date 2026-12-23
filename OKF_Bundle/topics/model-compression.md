---
type: Method
title: Model compression and quantization
description: Making LLMs smaller and cheaper to run, mainly through quantization (INT8/INT4 weights, post-training quantization, QLoRA), plus distillation and pruning.
tags: [method, efficiency, inference, quantization]
aliases: [quantization, INT8, INT4, 4-bit, 8-bit, GPTQ, LLM.int8, QLoRA, distillation, pruning, PTQ, QAT, bitsandbytes]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/9-5-model-compression.md"
    title: "A Survey of Large Language Models: 9.5 Model Compression (p. 85)"
  - id: s2
    resource: "/papers/llm-survey/9-5-2-other-model-compression-methods.md"
    title: "A Survey of Large Language Models: 9.5.2 Other Model Compression Methods (pp. 87–88)"
  - id: s3
    resource: "/papers/llm-survey/9-5-1-quantization-methods-part-1.md"
    title: "A Survey of Large Language Models: 9.5.1 Quantization Methods (part 1 of 3) (pp. 85–86)"
  - id: s4
    resource: "/papers/llm-survey/9-5-1-quantization-methods-part-2.md"
    title: "A Survey of Large Language Models: 9.5.1 Quantization Methods (part 2 of 3) (pp. 86–87)"
  - id: s5
    resource: "/papers/llm-survey/9-5-3-open-source-libraries.md"
    title: "A Survey of Large Language Models: 9.5.3 Open-source Libraries (p. 88)"
  - id: s6
    resource: "/papers/llm-survey/9-4-1-analysis-of-inference-efficiency.md"
    title: "A Survey of Large Language Models: 9.4.1 Analysis of Inference Efficiency (p. 83)"
  - id: s7
    resource: "/papers/helm/4-9-2-inference-efficiency.md"
    title: "Holistic Evaluation of Language Models: 4.9.2 Inference efficiency (pp. 34–35)"
---

# Model compression and quantization

## Summary

The [LLM survey](/papers/llm-survey/overview.md) covers three ways to compress LLMs. **Quantization** lowers the numeric precision of weights and activations. **Distillation** and **pruning** shrink the architecture itself ([9.5 Model Compression](/papers/llm-survey/9-5-model-compression.md), p. 85; [9.5.2](/papers/llm-survey/9-5-2-other-model-compression-methods.md), p. 87). This is what lets 7B–13B models run on consumer GPUs.

## What the papers say

### A Survey of Large Language Models
- **Two approaches:** quantization-aware training (QAT, needs retraining) and **post-training quantization (PTQ)**, which needs no retraining and is preferred for LLMs because it is much cheaper ([9.5.1 Quantization Methods](/papers/llm-survey/9-5-1-quantization-methods-part-1.md), p. 85).
- **Why LLMs are hard to quantize:** large **outlier** values appear in hidden activations once models reach about 6.7B parameters. LLM.int8() handles these outlier dimensions separately (mixed-precision decomposition).
- **Other PTQ ideas:** protect *salient weights* (PB-LLM, SpQR, APTQ, OWQ), and use *fine-grained* quantization, e.g. ZeroQuant with token-wise activation and group-wise weight quantization, often with group size 128 (p. 85).
- **Practical findings** ([9.5.1, parts 2–3](/papers/llm-survey/9-5-1-quantization-methods-part-2.md), p. 87):
  - INT8 weight quantization usually works with no performance loss.
  - INT4/INT3 needs special strategies to limit degradation.
  - QAT showed promising 4-bit results on weights and the KV cache, but not on 4-bit activations.
  - Efficient fine-tuning helps quantized models: **QLoRA** adds 16-bit LoRA adapters to a 4-bit model.
- **Experiment:** quantized LLaMA 7B/13B (via bitsandbytes `load_in_8bit` / `load_in_4bit`) were evaluated on AlpacaFarm, MMLU and BBH, with memory use reported (Table 21, [9.5.2](/papers/llm-survey/9-5-2-other-model-compression-methods.md), p. 87).
- **Libraries** (e.g. llama.cpp, bitsandbytes, GPTQ) are listed in [9.5.3 Open-source Libraries](/papers/llm-survey/9-5-3-open-source-libraries.md) (p. 88). Inference-time optimization is in [9.4](/papers/llm-survey/9-4-1-analysis-of-inference-efficiency.md) (p. 83).

### HELM
- Measures inference cost as an [efficiency](/topics/efficiency.md) metric (denoised and idealized runtime), the cost compression aims to reduce ([4.9.2](/papers/helm/4-9-2-inference-efficiency.md), p. 34).

## Related topics
- [Efficiency](/topics/efficiency.md)
- [Parameter-efficient fine-tuning](/topics/parameter-efficient-fine-tuning.md) (LoRA, QLoRA)
- [LLaMA](/topics/llama.md)
