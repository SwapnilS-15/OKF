---
type: Paper Section
title: "9.5.3 Open-source Libraries"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.3 Open-source Libraries, p. 88."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.5 Model Compression", "9.5.3 Open-source Libraries"]
pages: [88, 88]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=88"
    title: "A Survey of Large Language Models, p. 88"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.5.3 Open-source Libraries

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.3 Open-source Libraries · p. 88*

[p. 88]

In this part, we briefly introduce the available open-source libraries for memory-efficient deployment.

**Quantization Libraries**. Next, we introduce three popular quantization libraries for LLMs, including:

• Bitsandbytes is developed based on the methods introduced in the papers of LLM.int8() [1001] and 8-bit

optimizers [1023]. It focuses on the quantization of both activations and weights for LLMs, including the support on 8-bit and 4-bit (NF4,FP4) matrix multiplication for efficient inference, as well as an 8-bit optimizer for efficient training.

• GPTQ-for-LLaMA is developed specially for quantizing LLaMA models. It enables 4-bit quantization of LLaMA models of varied sizes based on the GPTQ algorithm [1009]. Also, it provides a comparison with bitsandbytes in both memory and performance (PPL) on the project website.

• AutoGPTQ is a quantization package developed based on the GPTQ algorithm [1009], which supports INT4 quantization for LLMs. It includes a number of quantized models in the library, and supports LoRA by integrating with HuggingFace PEFT library.

• llama.cpp makes it feasible to run quantized LLaMA models on a MacBook device. It supports INT4, INT5 and INT8 quantization, which is developed in efficient C/C++ implementation. It also supports a number of LLaMA based models, such as Alpaca and Vicuna.

**Other Libraries**. In addition, there are also libraries for supporting other model compression methods.

• Torch-Pruning  is a toolkit developed for generalpurpose structural pruning, including the pruning for vision models, diffusion models and large language models. It employs dependency graph for automatic structural pruning and supports several high-level pruners (e.g., MetaPruner and BNScalePruner).

• LLM-Pruner is designed specifically for the pruning of LLMs. It enables efficient gradient-based structral pruning for LLMs with minimal training samples and training time. Currently, it supports a number of LLMs, such as Baichuan, BLOOM, and LLaMA3.

## Links

- Topic: [Model compression and quantization](/topics/model-compression.md)
- Parent section: [9.5 Model Compression](/papers/llm-survey/9-5-model-compression.md)
- Previous section: [9.5.2 Other Model Compression Methods](/papers/llm-survey/9-5-2-other-model-compression-methods.md)
- Next section: [9.6 Retrieval-Augmented Generation](/papers/llm-survey/9-6-retrieval-augmented-generation-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
