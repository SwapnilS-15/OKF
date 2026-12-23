---
type: Paper Section
title: "9.5.1 Quantization Methods (part 1 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.1 Quantization Methods (part 1 of 3), pp. 85–86."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.5 Model Compression", "9.5.1 Quantization Methods"]
pages: [85, 86]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=85"
    title: "A Survey of Large Language Models, pp. 85–86"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.5.1 Quantization Methods (part 1 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.1 Quantization Methods · pp. 85–86*

[p. 85]

There are generally two major model quantization approaches, namely quantization-aware training (QAT) (requiring additional full model retraining) and post-training quantization (PTQ) (requires no model retraining). Compared with small-sized language models, two major differences need to be considered when designing or selecting quantization methods for LLMs. Firstly, LLMs consist of a huge number

[p. 86]

of parameters, and thus PTQ methods are more preferred due to a much lower computational cost than QAT methods. Secondly, LLMs exhibit very different activation patterns (i.e., large outlier features), and it becomes more difficult to quantize LLMs, especially hidden activations. Next, we will briefly review several representative PTQ methods for LLMs.

**Background for Quantization**. In this part, we present a general introduction of quantization techniques for neural networks. In neural network compression, quantization often refers to the mapping process from floating-point numbers to integers [1000], especially the 8-bit integer quantization (i.e., INT8 quantization). For neural network models, there are typically two kinds of data to be quantized, namely weights (model parameters) and activations (hidden activations), which are originally represented in floating-point numbers. To illustrate the essential idea of model quantization, we introduce a simple yet popular quantization function: xq = R(x/S) − Z, which transforms a floating number x into a quantized value xq. In this function, S and Z denote the scaling factor (involving two parameters α and β that determine the clipping range) and zero-point factor (determining symmetric or asymmetric quantization), respectively, and R(·) denotes the rounding operation that maps a scaled floating value to an approximate integer. As the reverse process, dequantization recovers the original value from the quantized value accordingly: x˜ = S·(xq+Z). The quantization error is calculated as the numerical difference between the original value x and the recovered value x˜. The range parameters α and β have a large impact on the quantization performance, which often need to be calibrated according to real data distributions, in either a static (offline) or dynamic way (runtime). For more details, we refer to the readers to the excellent survey [1000] about quantization methods on neural networks.

**Post-Training Quantization (PTQ)**. We first introduce the PTQ methods for LLMs.

• Mixed-precision decomposition. As found in [1001], extremely large values would occur in hidden activations (called the emergence of outliers) when the model size reaches 6.7B parameters or above. These outliers significantly influence the data distribution ranges of the hidden activations, making it challenging to conduct effective model quantization. To reduce the quantization error, a straightforward method is to separately process the outliers and the rest weight values. Specifically, LLM.int8() [1001] has observed that these outliers are mainly distributed in certain feature dimensions at Transformer layers. Based on this finding, a vector-wise quantization approach is proposed to separate the outliers and the rest in matrix multiplication.

• Salient weights protection. For Transformer based language models, there often exists a subset of weight values that are more sensitive to quantization, which are also referred to as salient weights [1002]. Unlike activation outliers, which occur dynamically during inference and may require complex runtime handling, weight outliers are static

and can be pre-processed before model deployment. By identifying and preserving these salient weights, the error associated with model quantization can be effectively reduced. In existing literature, various methods have been proposed to detect these salient weights. For instance, PB-LLM [1003] utilizes the magnitude of weights for finding critical weights, SpQR [1004] categorizes the outliers in weights into small groups by investigating the structural patterns, APTQ [1005] employs the Hessian trace as a sensitivity metric, and OWQ [1006] selects the top sensitive columns based on both the Hessian matrix and weight perturbations.

• Fine-grained quantization. For Transformer models, weights and activations are usually represented in the form of tensors. A straightforward approach is to use coarse-grained quantization parameters for the whole tensor (i.e., per-tensor quantization) [1007]. However, it usually leads to inaccurate reconstruction results. Thus, finegrained methods are proposed to reduce the quantization error. ZeroQuant [1008] adopts a token-wise quantization approach with dynamic calibration for compressing activations. Whereas for weights (easier to be quantized), it uses a group-wise quantization. In practice, a group size of 128 [1002, 1008] is commonly used for model quantization.

## Links

- Topic: [Model compression and quantization](/topics/model-compression.md)
- Continues in: [9.5.1 Quantization Methods (part 2)](/papers/llm-survey/9-5-1-quantization-methods-part-2.md)
- Parent section: [9.5 Model Compression](/papers/llm-survey/9-5-model-compression.md)
- Previous section: [9.5 Model Compression](/papers/llm-survey/9-5-model-compression.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
