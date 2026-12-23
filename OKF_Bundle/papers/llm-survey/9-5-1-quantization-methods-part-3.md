---
type: Paper Section
title: "9.5.1 Quantization Methods (part 3 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.1 Quantization Methods (part 3 of 3), p. 87."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.5 Model Compression", "9.5.1 Quantization Methods"]
pages: [87, 87]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=87"
    title: "A Survey of Large Language Models, p. 87"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.5.1 Quantization Methods (part 3 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.5 Model Compression › 9.5.1 Quantization Methods · p. 87*

[p. 87]

• INT8 weight quantization can often yield very good results on LLMs, while the performance of lower precision weight quantization depends on specific methods [1002, 1007, 1009, 1013]. In most cases, INT8 weight quantization can be effectively applied to reduce the memory footprint without performance degradation. While for INT4 (or INT3) weight quantization, existing methods rely on specific strategies to reduce the performance degradation, e.g., layerwise method [1008, 1009], activation-aware scaling [1002] and low-rank adapter tuning [1011]. Interestingly, LLMs seem to be less sensitive to low-bit weight quantization than small-sized language models [1013]. In practice, with the same memory cost, it is suggested to use a larger language model with a lower quantization precision rather than a smaller language model with a higher quantization precision. For example, a 4-bit 60B LLM is demonstrated to have better performance than an 8-bit 30B LLM [1014]. Moreover, focusing on emergent capabilities, the study [1015] finds that in-context learning, step-by-step reasoning, and instruction following all seem to be seldom affected with 4-bit weight quantization. This result suggests that INT4 quantization exhibits a favorable trade-off in terms of both total bits and performance of emergent abilities.

• Activations are more difficult to be quantized than weights [1001, 1007, 1013]. It has been found that large outliers would occur for Transformer language models having a size of 6.7B or above [1001]. This issue has been one of the most fundamental difficulties to quantize LLMs. To overcome this issue, various methods, e.g., mixed-precision decomposition [1001], fine-grained quantization [766, 1001]

and difficulty migration [1007], can be applied to alleviate the influence of outlier values. Since large outliers mainly exist in the activations of LLMs, small language models are more resistant to activation quantization [1013, 1015]. In practice, high-quality INT8 activation quantization is still a difficult task, though several methods can attain satisfying results. Further, lower precision activation quantization has still not been successfully explored, even for QAT methods [1012].

• Efficient fine-tuning enhanced quantization is a good option to enhance the performance of quantized LLMs [149, 1011]. The benefits of efficient fine-tuning methods in quantization can be twofold. Firstly, it can directly compensate for the performance degradation suffered from low-bit quantization. This can be achieved either by increasing the fitting capacity via updating high precision adapters [1013, 1015, 1016], or by finding a proper low-rank initizalization for LoRA fine-tuning [1017]. Secondly, it is flexible to support taskspecific or goal-specific fine-tuning of LLMs in a lightweight way [1011], e.g., instruction tuning or chat-oriented tuning, by only tuning the small adapters. Overall, it makes a good trade-off between the effectiveness and training cost, which provides a promising approach to enhancing the performance of quantized LLMs.

**Empirical Analysis on Quantization Experiments**. To further help readers understand the impact of quantization on LLMs, we also conduct a group of experiments to investigate the inference performance of quantized models here. Specifically, we focus on the fine-tuned LLaMA models (i.e., 7B and 13B) using popular SFT datasets, including FLAN-v2 [69], Alpaca-52K [187] and ShareGPT [153]. For evaluation, we utilize the same tasks in Table 10, and follow the quantization settings in the study [1015] examining the performance of quantized language models at three precision levels: 4-bit, 8-bit and 16-bit. The results are summarized in Table 21. As can be observed from Table 21, the results obtained with 8-bit and 4-bit weight quantization are close to the performance of 16-bit models while significantly reducing memory consumption. In practice, it is recommended to first examine the performance of 4-bit weight quantization for LLMs if reducing memory usage is a critical consideration for deployment.

## Links

- Previous part: [9.5.1 Quantization Methods (part 2)](/papers/llm-survey/9-5-1-quantization-methods-part-2.md)
- Next section: [9.5.2 Other Model Compression Methods](/papers/llm-survey/9-5-2-other-model-compression-methods.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
