---
type: Paper Section
title: "4.3.2 Scalable Training Techniques (part 2 of 2)"
description: "LLM Survey, 4 PRE-TRAINING › 4.3 Model Training › 4.3.2 Scalable Training Techniques (part 2 of 2), p. 30."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.3 Model Training", "4.3.2 Scalable Training Techniques"]
pages: [30, 30]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=30"
    title: "A Survey of Large Language Models, p. 30"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.2 Scalable Training Techniques (part 2 of 2)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.3 Model Training › 4.3.2 Scalable Training Techniques · p. 30*

[p. 30]

**Overall Training Suggestion.** In practice, the above training techniques, especially 3D parallelism, are often jointly used to improve the training throughput and large model loading. For instance, researchers have incorporated 8-way data parallelism, 4-way tensor parallelism, and 12-way pipeline parallelism, enabling the training of BLOOM [78] on 384 A100 GPUs. Currently, open-source libraries like DeepSpeed [74], Colossal-AI [203], and Alpa [328] can well support the three parallel training methods. To reduce the memory redundancy, ZeRO, FSDP, and activation recomputation techniques [77, 329] can be also employed for training LLMs, which have already been integrated into DeepSpeed, PyTorch, and Megatron-LM. In addition, the mixed precision training technique such as BF16 can be also leveraged to improve the training efficiency and reduce GPU memory usage, while it requires necessary support on hardware (e.g., A100 GPU). Because training large models is a time-intensive process, it would be useful to forecast the model performance and detect abnormal issues at an early stage. For this purpose, GPT-4 [46] has recently introduced a new mechanism called predictable scaling built on a deep learning stack, enabling the performance prediction of large models with a much smaller model, which might be quite useful for developing LLMs. In practice, one can further leverage the supporting training techniques of mainstream deep learning frameworks. For instance, PyTorch supports the data parallel training algorithm FSDP [330] (i.e., fully sharded data parallel), which allows for partial offloading of training computations to CPUs if desired.

## Links

- Previous part: [4.3.2 Scalable Training Techniques (part 1)](/papers/llm-survey/4-3-2-scalable-training-techniques-part-1.md)
- Next section: [5 POST-TRAINING OF LLMS](/papers/llm-survey/5-post-training-of-llms.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
