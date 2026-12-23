---
type: Paper Section
title: "9.3.1 Estimation of Training Memory Consumption"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training › 9.3.1 Estimation of Training Memory Consumption, pp. 81–82."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.3 Analysis and Optimization for Model Training", "9.3.1 Estimation of Training Memory Consumption"]
pages: [81, 82]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=81"
    title: "A Survey of Large Language Models, pp. 81–82"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.3.1 Estimation of Training Memory Consumption

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training › 9.3.1 Estimation of Training Memory Consumption · pp. 81–82*

[p. 81]

In this part, we will first estimate the GPU memory consumption for training LLMs.

**Model States Cost.** Model states often occupy the majority of memory during training, typically consisting of model parameters, gradients, and optimizer states. As introduced in Section 4.3.2, mixed precision training has been widely utilized in LLM training. For a model containing P parameters, both the model parameters and their gradients are typically stored as 16-bit floating-point numbers, requiring a total storage of 4P bytes (2P for the parameters and 2P for the gradients). When using optimizers such as Adam [318] or AdamW [975], an additional set of 32-bit floating-point numbers are needed to store the optimizer states, including the copy of model parameters, gradient momenta, and gradient variances, which leads to a total storage of 12P bytes (4P each for each of these components). Consequently, the total memory required for storing the model states during training is 16P bytes. For instance, training LLaMA-7B (P ≈ 6.7 × 10) requires around 100GB memory to store the model states alone.

**Activations Cost.** Activations are the intermediate states that require to be stored in the forward pass for gradient computation during backpropagation. For example, for a binary operation Y = W X, calculating the gradient ∂Y ∂W necessitates the input X, which should be preserved during the forward pass. In Table 18, we list the estimation of the activation memory consumption for different components within the Transformer model. Take LLaMA-7B

[p. 82]

(V = 32, 000, L = 32, H = 4, 096, H′ = 11, 008, N = 32) as an example, it would take 16GB memory to store activations per device under the setting B = 1, T = 2, 048.

TABLE 18: The activation memory consumption of each computation within the LLaMA model based on research work [976]. We denote batch size by B, sequence length by T, the vocabulary size by V , the number of head in the attention module by N, the dimension of each head by D, the hidden size by H (H = ND), and the intermediate size inside FFN by H′. Equations ➀-➈ are layer-wise and need to be multiplied by the number of the layers L when computing the total consumption.

Equations

Activation consumption

➀ Q, K,V = **XW** store X with size 2BT H ➁ Q, K = RoPE(Q, K) store Q and K with size 4BT H ➂ O = Attn (Q, K,V ) store Q, K, and V with size 6T H and results of softmax with size 2BT 2N

➃ X = OW

store O with size 2BT H ➄ X = Add&Norm(X) store X with size 2BT H ➅ G, U = X[W,W] store X with size 2BT H

➆ D = Swish(G) · U

store G and U with size 4BT H′

store D with size 2BT H′

➇ X = **DW** ➈ X = Add&Norm(X) store X with size 2BT H ➉ CE(softmax(**XW**)) store X with size 2BT H and results of softmax with size 4BT V

**Other Memory Cost.** In addition to the main factors affecting GPU memory consumption discussed above, the memory usage also includes the following aspects:

• Deep learning frameworks. The PyTorch framework requires approximately 1GB of GPU memory when loading its core functions. This is the essential overhead for the framework to operate.

• Distributed frameworks. When utilizing distributed training frameworks (e.g., DeepSpeed), its GPU memory usage can fluctuate between 1GB and 4GB. The exact amount depends on the level of optimization and the hyperparameter settings. This portion of the memory is primarily used to optimize memory management and communication efficiency during the training process.

• Intermediate results and memory fragmentation. Besides the activations, there also exist intermediate results that will affect the peak memory consumption. Take the computation of the softmax function in Equation ➉ as an example, the implementation of the Transformers library requires an additional 8BT V bytes of memory, as it needs to store two additional copies of the 32-bit input (4BT V bytes each). Moreover, during the training process, memory fragmentation occurs due to the non-contiguous allocation and release of memory, typically leading to an additional 0.5GB to 1GB of memory consumption.

## Links

- Topic: [Efficiency](/topics/efficiency.md)
- Parent section: [9.3 Analysis and Optimization for Model Training](/papers/llm-survey/9-3-analysis-and-optimization-for-model-training.md)
- Previous section: [9.3 Analysis and Optimization for Model Training](/papers/llm-survey/9-3-analysis-and-optimization-for-model-training.md)
- Next section: [9.3.2 Memory Optimization Methods](/papers/llm-survey/9-3-2-memory-optimization-methods.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
