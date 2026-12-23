---
type: Paper Section
title: "9.5.1 Quantization Methods (part 2 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.1 Quantization Methods (part 2 of 3), pp. 86–87."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.5 Model Compression", "9.5.1 Quantization Methods"]
pages: [86, 87]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=86"
    title: "A Survey of Large Language Models, pp. 86–87"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.5.1 Quantization Methods (part 2 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.1 Quantization Methods · pp. 86–87*

[p. 86]

• Balancing the quantization difficulty. Considering that weights are easier to be quantized than activations, SmoothQuant [1007] proposes to migrate the difficulty from activations to weights. Specially, they incorporate a scaling transformation to balance the difficulty between weights and activations in a linear layer: Y = (Xdiag(s)) · (diag(s)W). By introducing an mathematically equivalent transformation, this formula controls the quantization difficulty through the scaling factor s. To set s, it incorporates a migration strength parameter α to balance the difficulties, where each entry sj = max(xj )α/ max(wj )(1−α) is determined by the migration strength.

• Layerwise quantization. This approach finds optimal quantized weights that minimize a layerwise reconstruction loss: arg minWc ∥ WX − WX c ∥22. To efficiently optimize this objective, GPTQ [1009] improves the original optimal brain quantization (OBQ) [1010] method by fixing the quantization order of weights for all rows. Further, with specially designed methods (i.e., lazy batch-updates and Cholesky reformulation), GPTQ is feasible to quantize very large models (e.g., 175B OPT) in 3 or 4 bit precision. More recently, AWQ [1002] further simplifies the optimization form by incorporating activation-aware scaling for weights, which resembles the idea of SmoothQuant [1007]: weights corresponding to outlier activations are more important to be precisely quantized. It does not directly optimize the reconstruction loss, but instead performs simple hyperparameter search to achieve the minimal loss on calibration data.

These strategies in the above methods can be jointly used to improve the quantization performance. In order to achieve high-efficiency implementation, quantization methods also rely on hardware- or system-level support (e.g., efficient GPU kernels or hardware-friendly group partition).

context of LLMs, the line of quantization work on small-sized language models (e.g., BERT) has not been included in this survey.

**Other Quantization Methods**. In the above, we mainly focus on PTQ methods, and next introduce two recent studies

48. Since we mainly focus on discussing quantization methods in the

[p. 87]

that explore efficient fine-tuning methods or QAT methods for quanitizing LLMs.

• Efficient fine-tuning enhanced quantization. For post-training quantization, direct low-bit quantization (e.g., INT4 quantization) often results in large performance degradation. To overcome this challenge, QLoRA [1011] incorporates additional small tunable adapters (16-bit precision) into the quantized models, to achieve an efficient, high-precision model fine-tuning. It combines the merits of LoRA (See Section 5.3.1) and quantization methods. The experiment results show that 4-bit quantized models can achieve the full 16-bit fine-tuning performance by QLoRA.

• Quantization-aware training (QAT) for LLMs. A recent study [1012] explores the effect of QAT methods by applying a data-free distillation method to compress the weights, activations as well as key-value cache. By conducting extensive experiments based on LLaMA, they show promising results with 4-bit quantization on both weights and keyvalue cache, but not on 4-bit activation quantization, which still needs more exploration.

**Empirical Analysis and Findings.** Quantization has currently become a common technique to reduce the memory footprint and latency of LLMs in deployment. In particular, it is important to understand what level of precision (e.g., INT8 or INT4) can be applied to quantize different parts of LLMs (e.g., weights or activations), while retaining a high accuracy. In this part, we first summarize the major findings about the quantization of LLMs in existing literature, and then present some empirical analysis with quantization experiments.

## Links

- Topic: [Model compression and quantization](/topics/model-compression.md)
- Topic: [Parameter-efficient fine-tuning (PEFT)](/topics/parameter-efficient-fine-tuning.md)
- Previous part: [9.5.1 Quantization Methods (part 1)](/papers/llm-survey/9-5-1-quantization-methods-part-1.md)
- Continues in: [9.5.1 Quantization Methods (part 3)](/papers/llm-survey/9-5-1-quantization-methods-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
