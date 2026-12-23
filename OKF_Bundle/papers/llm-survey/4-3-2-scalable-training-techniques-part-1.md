---
type: Paper Section
title: "4.3.2 Scalable Training Techniques (part 1 of 2)"
description: "LLM Survey, 4 PRE-TRAINING › 4.3 Model Training › 4.3.2 Scalable Training Techniques (part 1 of 2), pp. 29–30."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.3 Model Training", "4.3.2 Scalable Training Techniques"]
pages: [29, 30]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=29"
    title: "A Survey of Large Language Models, pp. 29–30"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.2 Scalable Training Techniques (part 1 of 2)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.3 Model Training › 4.3.2 Scalable Training Techniques · pp. 29–30*

[p. 29]

As the model and data sizes increase, it has become challenging to efficiently train LLMs under a limited computational resource. Especially, two primary technical issues are required to be resolved, i.e., increasing training throughput and loading larger models into GPU memory. In this part, we review several widely used approaches in existing work to address the above two challenges, namely 3D parallelism [75, 321, 322] and mixed precision training [323], and also give general suggestions about how to utilize them for training.

**3D Parallelism.** 3D parallelism is actually a combination of three commonly used parallel training techniques, namely data parallelism, pipeline parallelism [321, 322], and tensor parallelism [75]. We next introduce the three parallel training techniques.

• Data parallelism. Data parallelism is one of the most fundamental approaches to improving the training throughput. It replicates the model parameters and optimizer states across multiple GPUs and then distributes the whole training corpus into these GPUs. In this way, each GPU only needs to process the assigned data for it, and performs the forward and backward propagation to obtain the gradients. The computed gradients on different GPUs will be further aggregated to obtain the gradients of the entire batch for updating the models in all GPUs. In this way, as the calculations of gradients are independently performed on different GPUs, the data parallelism mechanism is highly scalable, enabling the way that increases the number of GPUs to improve training throughput. Furthermore, this

parallelism and pipeline parallelism in some work [75].

technique is simple in implementation, and most of existing popular deep learning libraries have already implemented data parallelism, such as TensorFlow and PyTorch.

• Pipeline parallelism. Pipeline parallelism aims to distribute the different layers of a LLM into multiple GPUs. Especially, in the case of a Transformer model, pipeline parallelism loads consecutive layers onto the same GPU, to reduce the cost of transmitting the computed hidden states or gradients between GPUs. However, a naive implementation of pipeline parallelism may result in a lower GPU utilization rate as each GPU has to wait for the previous one to complete the computation, leading to the unnecessary cost of bubbles overhead [321]. To reduce these bubbles in pipeline parallelism, GPipe [321] and PipeDream [322] propose the techniques of padding multiple batches of data and asynchronous gradient update to improve the pipeline efficiency.

• Tensor parallelism. Tensor parallelism is also a commonly used technique that aims to decompose the LLM for multi-GPU loading. Unlike pipeline parallelism, tensor parallelism focuses on decomposing the tensors (the parameter matrices) of LLMs. For a matrix multiplication operation Y = XA in the LLM, the parameter matrix A can be split into two submatrices, A1 and A2, by column, which can be expressed as Y = [XA1, XA2]. By placing matrices A1 and A2 on different GPUs, the matrix multiplication operation would be invoked at two GPUs in parallel, and the final result can be obtained by combining the outputs from the two GPUs through across-GPU communication. Currently, tensor parallelism has been supported in several open-source libraries, e.g., Megatron-LM [75], and can be extended to higher-dimensional tensors. Also, Colossal-AI has implemented tensor parallelism for higher-dimensional tensors [324–326] and proposed sequence parallelism [327] especially for sequence data, which can further decompose the attention operation of the Transformer model.

**Mixed Precision Training.** In previous PLMs (e.g., BERT [23]), 32-bit floating-point numbers, also known as FP32, have been predominantly used for pre-training. In recent years, to pre-train extremely large language models, some studies [323] have started to utilize 16-bit floating-

24. Model parallelism is a more broader term that includes tensor

[p. 30]

point numbers (FP16), which reduces memory usage and communication overhead. Additionally, as popular NVIDIA GPUs (e.g., A100) have twice the amount of FP16 computation units as FP32, the computational efficiency of FP16 can be further improved. However, existing work has found that FP16 may lead to the loss of computational accuracy [64, 78], which affects the final model performance. To alleviate it, an alternative called Brain Floating Point (BF16) has been used for training, which allocates more exponent bits and fewer significant bits than FP16. For pre-training, BF16 generally performs better than FP16 on representation accuracy [78].

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Continues in: [4.3.2 Scalable Training Techniques (part 2)](/papers/llm-survey/4-3-2-scalable-training-techniques-part-2.md)
- Parent section: [4.3 Model Training](/papers/llm-survey/4-3-model-training.md)
- Previous section: [4.3.1 Optimization Setting](/papers/llm-survey/4-3-1-optimization-setting.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
