---
type: Paper Section
title: "3.4 Library Resource (part 1 of 2)"
description: "LLM Survey, 3 RESOURCES OF LLMS › 3.4 Library Resource (part 1 of 2), p. 16."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["3 RESOURCES OF LLMS", "3.4 Library Resource"]
pages: [16, 16]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=16"
    title: "A Survey of Large Language Models, p. 16"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.4 Library Resource (part 1 of 2)

*A Survey of Large Language Models › 3 RESOURCES OF LLMS › 3.4 Library Resource · p. 16*

[p. 16]

In this part, we briefly introduce a series of available libraries for developing LLMs.

• **Transformers** [201] is an open-source Python library for building models using the Transformer architecture, which is developed and maintained by Hugging Face. It has a simple and user-friendly API, making it easy to use and customize various pre-trained models. It is a powerful library with a large and active community of users and developers who regularly update and improve the models and algorithms.

• **DeepSpeed** [74] is a deep learning optimization library (compatible with PyTorch) developed by Microsoft, which has been used to train a number of LLMs, such as MT-NLG [113] and BLOOM [78]. It provides the support of various optimization techniques for distributed training, such as memory optimization (ZeRO technique, gradient checkpointing), and pipeline parallelism.

• **Megatron-LM** [75–77] is a deep learning library developed by NVIDIA for training large-scale language models. It also provides rich optimization techniques for distributed training, including model and data parallelism, mixedprecision training, and FlashAttention. These optimization techniques can largely improve the training efficiency and speed, enabling efficient distributed training across GPUs.

• **JAX** [202] is a Python library for high-performance machine learning algorithms developed by Google, allowing users to easily perform computations on arrays with hardware acceleration (e.g., GPU or TPU). It enables efficient computation on various devices and also supports several featured functions, such as automatic differentiation and just-in-time compilation.

• **Colossal-AI** [203] is a deep learning library developed by HPC-AI Tech for training large-scale AI models. It is implemented based on PyTorch and supports a rich collection of parallel training strategies. Furthermore, it can also optimize heterogeneous memory management with methods proposed by PatrickStar [204]. Recently, a ChatGPT-like model called ColossalChat [205] has been publicly released with two versions (7B and 13B), which are developed using Colossal-AI based on LLaMA [57].

• **BMTrain** [206] is an efficient library developed by OpenBMB for training models with large-scale parameters in a distributed manner, which emphasizes code simplicity, low resource, and high availability. BMTrain has already incorporated several common LLMs (e.g., Flan-T5 [69] and GLM [93]) into its ModelCenter, where developers can use these models directly.

• **FastMoE** [207] is a specialized training library for MoE (i.e., mixture-of-experts) models. It is developed based on PyTorch, prioritizing both efficiency and user-friendliness in its design. FastMoE simplifies the process of transferring Transformer models to MoE models and supports both data parallelism and model parallelism during training.

• **vLLM** [208] is a fast, memory efficient, and easyto-use library for LLM inference and serving. To enable fast inference, it is specially optimized with high serving throughput, effective attention memory management using PagedAttention [208], continuous batching, and optimized CUDA kernels. Furthermore, vLLM also supports various

decoding algorithms, tensor parallelism and streaming outputs. To ease the integration with other systems, vLLM is friendly to the use of HuggingFace models, and also provide OpenAI-compatible API servers.

• **DeepSpeed-MII** [209] is also a memory efficient Python library developed by DeepSpeed [74]. It aims to democratize LLMs inference by prioritizing high throughput, low latency, and cost-effectiveness. DeepSpeed-MII achieves accelerated text generation inference by leveraging four essential technologies: blocked KV caching, continuous batching, dynamic SplitFuse, and high-performance CUDA Kernels. It currently supports over 13,000 models across three popular model architectures, such as LLaMA [57], Mistral [137], and OPT [90].

• **DeepSpeed-Chat** [210] is a fast, cost-effective, and easy-to-use system framework that enables the integration of the complete RLHF process during model training. It is featured by three major functionalities: (1) it simplifies the training and inference process for ChatGPT-like models, enabling using a simple script to implement multiple training or inference steps; (2) it replicates the training mode of InstructGPT [66] and provides a complete pipeline for three training steps (i.e., SFT, reward model fine-tuning, and RLHF); (3) it integrates the training engine and inference engine of Deepspeed into a unified hybrid engine (Deepspeed HE) for RLHF training, which enables seamless switch between training and inference modes, and leveraging various optimizations from DeepSpeed Inference.

## Links

- Continues in: [3.4 Library Resource (part 2)](/papers/llm-survey/3-4-library-resource-part-2.md)
- Parent section: [3 RESOURCES OF LLMS](/papers/llm-survey/3-resources-of-llms.md)
- Previous section: [3.3.2 Alignment Datasets](/papers/llm-survey/3-3-2-alignment-datasets.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
