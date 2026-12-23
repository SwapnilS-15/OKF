---
type: Paper Section
title: "9.3.2 Memory Optimization Methods"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training › 9.3.2 Memory Optimization Methods, p. 82."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.3 Analysis and Optimization for Model Training", "9.3.2 Memory Optimization Methods"]
pages: [82, 82]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=82"
    title: "A Survey of Large Language Models, p. 82"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.3.2 Memory Optimization Methods

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training › 9.3.2 Memory Optimization Methods · p. 82*

[p. 82]

Based on the aforementioned analysis, we will next introduce several typical methods for optimizing the memory usage for training LLMs.

**Gradient Checkpointing.** Gradient checkpointing [329], also known as activation recomputation, is a technique

used to optimize memory usage during backpropagation. Specifically, the activations need to be retained during the forward pass. However, storing all activation values for each layer requires a significant amount of memory resources (detailed in Table 18). To reduce the memory cost, gradient checkpointing retains only a subset of the activations during the forward pass and recomputes these values during the backward pass to save memory, albeit with additional computational overhead. In implementation, gradient checkpointing typically involves storing the input of each Transformer layer and recomputing the corresponding activation values during backpropagation.

**ZeRO.** Zero redundancy optimizer (ZeRO) [977] technique, proposed by the DeepSpeed library, focuses on alleviating the issue of memory redundancy in data parallelism. As mentioned in Section 4.3.2, data parallelism requires each GPU to store the same copy of the model states, resulting in a memory consumption of 16P bytes per GPU. A direct side effect of data parallelism is that it memory redundancy issues, since not all of the above data is necessary to be retained on each GPU. To resolve it, the ZeRO technique aims to retain only a fraction of data on each GPU, while the rest data can be obtained from other GPUs when required. Specifically, ZeRO provides three strategies, depending on how the three parts of the data are stored, namely optimizer state partitioning (ZeRO-1), gradient partitioning (ZeRO-2), and parameter partitioning (ZeRO-3). Empirical results indicate that the first two strategies do not increase the communication overhead, and the third solution increases about 50% communication overhead but saves memory proportional to the number of GPUs. PyTorch has implemented a similar technique as ZeRO, called fully sharded data parallel (FSDP) [330].

**Offload.** In GPU-limited environments, DeepSpeed has proposed the offload technique [978], which can significantly reduce the GPU memory required for training by offloading part of the model states and computational overhead to CPU memory. Specifically, gradients and optimizer states would be offloaded to CPU memory, with only the model parameters kept on GPU. The computationally intensive forward and backward propagation still need to be performed on GPU to ensure efficiency, while parameter update, which requires relatively fewer computations, are executed on CPU to reduce GPU memory overhead. Furthermore, Infinity [979] allows training models that exceed the GPU memory limits by utilizing high-speed disk storage (e.g., NVMe).

## Links

- Parent section: [9.3 Analysis and Optimization for Model Training](/papers/llm-survey/9-3-analysis-and-optimization-for-model-training.md)
- Previous section: [9.3.1 Estimation of Training Memory Consumption](/papers/llm-survey/9-3-1-estimation-of-training-memory-consumption.md)
- Next section: [9.3.3 Efficiency Optimization Methods](/papers/llm-survey/9-3-3-efficiency-optimization-methods.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
