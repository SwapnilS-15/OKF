---
type: Paper Section
title: "9.3.3 Efficiency Optimization Methods"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training › 9.3.3 Efficiency Optimization Methods, pp. 82–83."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.3 Analysis and Optimization for Model Training", "9.3.3 Efficiency Optimization Methods"]
pages: [82, 83]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=82"
    title: "A Survey of Large Language Models, pp. 82–83"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.3.3 Efficiency Optimization Methods

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training › 9.3.3 Efficiency Optimization Methods · pp. 82–83*

[p. 82]

In addition to memory-saving techniques, it is also crucial to maintain computational throughput as the model scales. In what follows, we will describe two representative efficiency optimization methods.

**FlashAttention.** FlashAttention [303, 980] is an optimization method for the attention mechanism that significantly reduces the memory transfer during attention computation. The core idea is to minimize the storage of intermediate results and directly obtain the final result. According to the attention computation equation softmax( QK⊺ )V , multiple √D

[p. 83]

intermediate results, such as QK⊺ and the attention score matrix, need to be explicitly retained, leading to numerous memory read-write operations. FlashAttention uses specially designed methods, such as matrix partition and operator fusion, to keep intermediate results in the cache until the final result is obtained, thus reducing the amount of memory read and write operations. Additionally, FlashAttention can effectively reduce the peak memory usage and activation memory consumption (Section 9.3) during the LLM training and inference. By using FlashAttention, LLaMA-2 (7B) with a sequence length of 2,048 and a batch size of 8 requires only one-tenth of the computation time compared to the standard method.

**Sequence Parallelism.** Compared with the 3D parallelism introduced in Section 4.3, sequence parallelism can be considered a fourth parallelism dimension in pre-training, particularly when handling long data sequences. The core idea is to partition the sequence across multiple devices for parallel computation. The primary challenge lies in minimizing communication across the devices during attention computation. DeepSpeed-Ulysses [981] partitions the sequence along the hidden dimension, allowing each device to receive a subset of the attention heads and compute attention for different heads in parallel. In comparison, Ring Attention [982] partitions the sequence along the length dimension, where the query matrices on each device are in turn computed with the key and value matrices on other devices. Furthermore, Ring Attention is also compatible with FlashAttention and can be considered as its distributed extension.

## Links

- Parent section: [9.3 Analysis and Optimization for Model Training](/papers/llm-survey/9-3-analysis-and-optimization-for-model-training.md)
- Previous section: [9.3.2 Memory Optimization Methods](/papers/llm-survey/9-3-2-memory-optimization-methods.md)
- Next section: [9.4 Analysis and Optimization for Model Inference](/papers/llm-survey/9-4-analysis-and-optimization-for-model-inference.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
