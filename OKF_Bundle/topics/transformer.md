---
type: Method
title: Transformer architecture
description: The attention-based neural network that underlies essentially all LLMs and foundation models; LLMs use encoder-decoder, causal-decoder or prefix-decoder variants.
tags: [architecture, method, llm, deep-learning]
aliases: [Transformer, transformers, self-attention, multi-head attention, decoder-only, causal decoder, encoder-decoder, prefix decoder, RoPE, RMSNorm, SwiGLU]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/4-2-1-typical-architectures-part-1.md"
    title: "A Survey of Large Language Models: 4.2.1 Typical Architectures (part 1 of 3) (p. 22)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md"
    title: "GPT-4 Technical Report: 2 Scope and Limitations of this Technical Report (p. 2)"
  - id: s3
    resource: "/papers/llm-survey/4-2-1-typical-architectures-part-2.md"
    title: "A Survey of Large Language Models: 4.2.1 Typical Architectures (part 2 of 3) (pp. 22–23)"
  - id: s4
    resource: "/papers/llm-survey/4-2-2-detailed-configuration-part-1.md"
    title: "A Survey of Large Language Models: 4.2.2 Detailed Configuration (part 1 of 3) (pp. 23–24)"
  - id: s5
    resource: "/papers/llm-survey/4-2-5-summary-and-discussion.md"
    title: "A Survey of Large Language Models: 4.2.5 Summary and Discussion (pp. 27–28)"
  - id: s6
    resource: "/papers/llm-survey/4-2-3-pre-training-tasks.md"
    title: "A Survey of Large Language Models: 4.2.3 Pre-training Tasks (p. 26)"
  - id: s7
    resource: "/papers/llm-survey/4-2-4-decoding-strategy-part-1.md"
    title: "A Survey of Large Language Models: 4.2.4 Decoding Strategy (part 1 of 2) (pp. 26–27)"
  - id: s8
    resource: "/papers/llm-survey/9-1-1-scaling-position-embeddings.md"
    title: "A Survey of Large Language Models: 9.1.1 Scaling Position Embeddings (pp. 78–79)"
  - id: s9
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 1 of 3) (pp. 3–4)"
  - id: s10
    resource: "/papers/foundation-models/4-1-modeling.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.1 Modeling (p. 74)"
  - id: s11
    resource: "/papers/foundation-models/4-1-1-expressivity-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.1.1 Expressivity. (part 1 of 2) (pp. 75–76)"
  - id: s12
    resource: "/papers/foundation-models/4-1-2-scalability.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.1.2 Scalability. (pp. 76–77)"
  - id: s13
    resource: "/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 8 Limitations of autoregressive architecture highlighted by GPT-4 (p. 76)"
---

# Transformer architecture

## Summary

The Transformer (Vaswani et al., 2017) "has become the de facto backbone to develop various LLMs", thanks to its parallelizability and capacity. It made it possible to scale language models to hundreds of billions of parameters ([4.2.1 Typical Architectures](/papers/llm-survey/4-2-1-typical-architectures-part-1.md), p. 22). All five papers in this bundle describe their models as Transformers. GPT-4 is "a Transformer-style model pre-trained to predict the next token" ([2 Scope and Limitations](/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md), p. 2).

## What the papers say

### A Survey of Large Language Models
- **Three mainstream LLM architectures** ([4.2.1](/papers/llm-survey/4-2-1-typical-architectures-part-1.md), pp. 22–23):
  - **Encoder-decoder** (the original Transformer; e.g. T5, BART): the encoder self-attends over the input, and the decoder cross-attends to it and generates autoregressively.
  - **Causal decoder** (GPT series, OPT, BLOOM, PaLM, LLaMA): a unidirectional attention mask, so each token sees only past tokens. This is the most common LLM design.
  - **Prefix decoder** (GLM-130B, U-PaLM): bidirectional attention over the prefix and unidirectional attention over generated tokens.
- **Configurations** (Table 3, [4.2.1, part 2](/papers/llm-survey/4-2-1-typical-architectures-part-2.md), p. 23):
  - GPT-3: 175B, Pre-LayerNorm, learned position embeddings, GeLU, 96 layers.
  - PaLM: 540B, RoPE, SwiGLU, 118 layers.
  - LLaMA: 65B, Pre-RMSNorm, RoPE, SwiGLU.
  - T5: 11B encoder-decoder.
- **Detailed choices:** normalization (LayerNorm → RMSNorm/DeepNorm for stability and speed), normalization position, position embeddings (learned, relative, RoPE, ALiBi), activations (GeLU, SwiGLU/GeGLU) ([4.2.2 Detailed Configuration](/papers/llm-survey/4-2-2-detailed-configuration-part-1.md), pp. 23–25). Recommendations are in [4.2.5 Summary and Discussion](/papers/llm-survey/4-2-5-summary-and-discussion.md) (p. 27).
- **Pre-training objectives:** language modeling (decoder-only, e.g. GPT-3, PaLM), denoising autoencoding (corrupted spans), and Mixture-of-Denoisers / UL2 ([4.2.3 Pre-training Tasks](/papers/llm-survey/4-2-3-pre-training-tasks.md), p. 26). Decoding strategies are in [4.2.4](/papers/llm-survey/4-2-4-decoding-strategy-part-1.md) (p. 26).
- Long-context extensions (scaling position embeddings, adapting the context window) are in [9.1](/papers/llm-survey/9-1-1-scaling-position-embeddings.md) (p. 78).

### Foundation Models report
- The Transformer is one of the three ingredients of scale, with hardware and data ([1.1](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md), p. 4). The same Transformer approach now spans text, images, speech, proteins and more (homogenization of architectures).
- Five properties a foundation-model architecture needs: **expressivity, scalability, multimodality, memory capacity, compositionality** ([4.1 Modeling](/papers/foundation-models/4-1-modeling.md), p. 74; [4.1.1 Expressivity](/papers/foundation-models/4-1-1-expressivity-part-1.md), [4.1.2 Scalability](/papers/foundation-models/4-1-2-scalability.md)).

### Sparks of AGI
- The authors link GPT-4's planning failures to the autoregressive next-word-prediction setup of the architecture. See [planning limitations](/topics/planning-limitations-of-autoregressive-models.md) ([8](/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md), p. 76).

## Related topics
- [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- [Large language model](/topics/large-language-model.md)
- [Scaling laws](/topics/scaling-laws.md)
- [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
