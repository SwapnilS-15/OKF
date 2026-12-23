---
type: Paper Section
title: "9.5.2 Other Model Compression Methods"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.2 Other Model Compression Methods, pp. 87–88."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.5 Model Compression", "9.5.2 Other Model Compression Methods"]
pages: [87, 88]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=87"
    title: "A Survey of Large Language Models, pp. 87–88"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.5.2 Other Model Compression Methods

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.2 Other Model Compression Methods · pp. 87–88*

[p. 87]

In addition to model quantization, we next introduce two other model compression methods for LLMs, namely model distillation and model pruning. Unlike model quantization, model distillation and pruning aim to simplify the model architecture, thereby reducing the total number of parameters.

**Distillation for LLMs.** In general, model distillation aims to transfer the capabilities from a capable model (referred to as the teacher model) to a less capable model (referred to as the student model), thereby achieving the compression of the capable model. Based on whether the weights of teacher models are accessible, one can employ either the white-box approach or the black-box approach for LLM distillation. The white-box approach often employs the traditional knowledge distillation technique, which incorporates additional loss functions (i.e., distillation loss) for

[p. 88]

TABLE 21: Evaluation results for quantized LLaMA models (7B and 13B). We employ existing model checkpoints provided by [350] for quantization experiments, which have been fine-tuned on FLAN-v2, Alpaca-52K, and ShareGPT, respectively. Specifically, we report the performance with AlpacaFarm, MMLU, and BBH, as well as the memory usage of the loaded model (Mem.). For quantization, we employ bitsandbytes to quantize the 16-bit models to 8/4 bits by specifying the commands load\_in\_8bit and load\_in\_4bit when loading the weights. It is worth noting that we select text-davinci-003 as the baseline model for the AlpacaFarm dataset.

```
                                                    16-bit                                           8-bit                                            4-bit
Models          SFT Dataset
                                AlpacaFarm     MMLU BBH Mem.(GiB)                AlpacaFarm     MMLU BBH Mem.(GiB)               AlpacaFarm      MMLU BBH Mem.(GiB)
LLaMA (7B)      FLAN-v2             6.65         47.34    35.05      12.58           6.15        47.02     35.17       6.65          7.83         46.23    34.77       3.94
                Alpaca-52K          32.55        40.87    33.66      12.58          33.60        39.98     34.38       6.65          29.57        39.24    32.80       3.94
                ShareGPT            72.05        41.30    32.90      12.58          72.86        39.34     32.71       6.65          70.31        40.08    32.11       3.94
LLaMA (13B)     FLAN-v2             8.14         51.67    41.46      24.40           7.64        51.02     41.25      12.53          7.52         50.48    40.68       7.34
                Alpaca-52K          33.60        47.63    36.10      24.40          31.43        47.04     35.98      12.53          30.87        46.20    36.16       7.34
                ShareGPT            75.59        47.58    38.00      24.40          73.79        47.71     38.31      12.53          71.99        45.77    36.97       7.34
```

aligning the outputs or intermediate states of the student model to those of the teacher model. Based on this approach, MINILLM [1018] effectively distills the 13B LLaMA model down to a 7B model. The black-box approach [1019], on the other hand, can only make use of the textual response of the teacher model for training the student model. These studies mainly focus on utilizing the generated responses for enhancing the key capabilities from the teacher model [146, 384], such as in-context learning and chain-of-thought prompting.

**Pruning for LLMs.** The goal of model pruning is to minimize the number of parameters in a model while pre-serving its performance as much as possible. In general, model pruning methods can be categorized into two lines: structured pruning and unstructured pruning. Structured pruning aims to remove certain less important model components (e.g., neurons, channels, layers) that have minimal impact on performance. On the other hand, unstructured pruning mainly focuses on removing individual weights or connections within a neural network model without changing the model’s main structure. As for LLMs, unstructured pruning can generally lead to higher compression rates. For instance, SparseGPT [1020] achieves 60% unstructured sparsity for OPT-175B using unstructured pruning (i.e., 60% of the elements in the weights are masked), and the pruned LLM still retains a relatively low perplexity. With suitable strategies, structured pruning for LLMs can also achieve promising model compression rate. For instance, LLM-pruner [1021] selectively removes 20% of the non-essential parameters from LLaMA (7B) based on gradient information, while maintaining 93.6% performance of the original model. Furthermore, Sheared LLaMA [1022] introduces two techniques: targeted structured pruning and dynamic batch loading, which effectively prunes LLaMA-2 (7B) to a parameter size of 2.7B, while preserving 87.8% of the original model’s performance.

## Links

- Topic: [BIG-bench](/topics/big-bench.md)
- Topic: [LLaMA](/topics/llama.md)
- Topic: [MMLU](/topics/mmlu.md)
- Topic: [Model compression and quantization](/topics/model-compression.md)
- Parent section: [9.5 Model Compression](/papers/llm-survey/9-5-model-compression.md)
- Previous section: [9.5.1 Quantization Methods](/papers/llm-survey/9-5-1-quantization-methods-part-3.md)
- Next section: [9.5.3 Open-source Libraries](/papers/llm-survey/9-5-3-open-source-libraries.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
