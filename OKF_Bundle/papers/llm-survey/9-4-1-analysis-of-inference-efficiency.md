---
type: Paper Section
title: "9.4.1 Analysis of Inference Efficiency"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.1 Analysis of Inference Efficiency, p. 83."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.4 Analysis and Optimization for Model Inference", "9.4.1 Analysis of Inference Efficiency"]
pages: [83, 83]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=83"
    title: "A Survey of Large Language Models, p. 83"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.4.1 Analysis of Inference Efficiency

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.1 Analysis of Inference Efficiency · p. 83*

[p. 83]

Overall, the inference process of LLMs can be divided into two stages for overhead analysis: (1) the prefill stage, which computes the states and caches the key-value tensors for the input sequence; and (2) the decoding stage, which computes the states of the newly generated tokens, updates the keyvalue cache (KV cache, and continuously generate tokens in an auto-regressive way until the generation process is complete [984].

**Inference Efficiency Measurement.** To quantitatively analyze the inference efficiency, we next will introduce two widely-used metrics for measuring inference efficiency.

• GPU performance metrics. First, we introduce the compute capability and memory bandwidth to evaluate the efficiency of a certain GPU. The compute capability of a GPU refers to the number of floating-point operations (FLOP) that it can perform per second, measured in FLOP/s. The bandwidth of a GPU refers to the amount of memory read and write operations it can perform per second, measured in byte/s. The ratio of compute to bandwidth is known as the maximum arithmetic intensity of the GPU, denoted as Imax,

which is measured in FLOP/byte. For example, the halfprecision compute and bandwidth of the A100 GPU are 312 TFLOP/s and 2039GB/s, respectively. Correspondingly, its maximum arithmetic intensity is 142.51 FLOP/byte.

• Model efficiency metrics. Similarly, each operation (e.g., matrix multiplication) of the model can be measured by two corresponding metrics: the computation amount and the data transfer amount. The former refers to the total number of floating-point operations, measured in FLOPs. The latter refers to the total amount of GPU memory read and write operations, measured in bytes. Analogous to the arithmetic intensity of a GPU, the arithmetic intensity I of a model operation (e.g., matrix multiplication) can be defined as the ratio of computation to data transfer, with units of FLOP/byte.

When the model’s arithmetic intensity I is less than the GPU’s maximum arithmetic intensity Imax, it indicates that the maximum memory bandwidth of the GPU is lower than the speed required. Consequently, the model’s efficiency will primarily be limited by memory bandwidth, and the operation is called memory-bound. Conversely, when I exceeds Imax, it suggests that the GPU’s maximum floatingpoint operation speed is lower than the speed required. In this case, the model’s efficiency will mainly be constrained by the GPU’s compute capability, and the operation is called

compute-bound.

**Bottleneck Analysis.** Based on the above analysis, we can obtain the arithmetic intensity for each operation during both the prefill and decoding stages, as shown in Tables 19 and 20, thereby better identifying the bottleneck operations in the inference process.

• Prefill stage. In the following analysis, we will still take the LLaMA (7B) model in Table 18 as an example (N = 32, D = 128, H = 4096) and assume a batch size of 8 and a sequence length of 1024 (i.e., B = 8, T = 1024). Substituting these values into Table 19, we can find that the arithmetic intensity for linear transformations (Equations ➀➃➅➇) is approximately 2730.67, for multi-head attention (Equation ➂) it is approximately 114.67, while the intensity for other operations (Equations ➁➄➆➉) is around 1. When using an A100 (80G) GPU with Imax = 142.51, the arithmetic intensities of the linear transformations and multi-head attention operations are all above or close to the maximum value. Given that these operations occupy the majority of the computations during the prefill stage, we can conclude that prefill stage is actually compute-bound.

• Decoding stage. Similarly, substituting these values into the arithmetic intensity formulas in Table 20 for the decoding stage reveals that the arithmetic intensities of the linear transformations and multi-head attention are all below 8, which is much lower than the A100 GPU’s maximum intensity 142.51. This indicates that the decoding stage is constrained by the GPU’s data transfer speed (i.e., memorybound), a problem commonly referred to as the memory wall. The analysis indicates that inefficiencies in LLM inference primarily occur during the decoding stage.

## Links

- Topic: [Efficiency](/topics/efficiency.md)
- Topic: [Model compression and quantization](/topics/model-compression.md)
- Parent section: [9.4 Analysis and Optimization for Model Inference](/papers/llm-survey/9-4-analysis-and-optimization-for-model-inference.md)
- Previous section: [9.4 Analysis and Optimization for Model Inference](/papers/llm-survey/9-4-analysis-and-optimization-for-model-inference.md)
- Next section: [9.4.2 System-level Optimization](/papers/llm-survey/9-4-2-system-level-optimization-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
