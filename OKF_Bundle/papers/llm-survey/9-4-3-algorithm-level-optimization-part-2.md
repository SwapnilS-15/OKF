---
type: Paper Section
title: "9.4.3 Algorithm-level Optimization (part 2 of 2)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.3 Algorithm-level Optimization (part 2 of 2), p. 85."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.4 Analysis and Optimization for Model Inference", "9.4.3 Algorithm-level Optimization"]
pages: [85, 85]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=85"
    title: "A Survey of Large Language Models, p. 85"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.4.3 Algorithm-level Optimization (part 2 of 2)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.3 Algorithm-level Optimization · p. 85*

[p. 85]

**Early Exit.** It has been found that in multi-layer Transformer models, it may not be necessary to perform the computation through all layers to reliably predict the next token [996]. Based on this idea, several studies [996, 997] have proposed improved generation methods based on early exit. During model decoding, when the conditions for early exit are satisfied, the model can directly use intermediate computation results from certain layers to generate tokens, thereby improving the inference efficiency. To determine the exit condition, prediction confidence [997] or the entropy [996] of the next token’s generation probability distribution can be used as reference measures. More recently, mixtureof-depths [998] has proposed to dynamically adjust the computation load of each layer. Similar to MoE networks, the mixture-of-depths method calculates a score for each layer’s input via a routing network. If the score exceeds a preset threshold, the layer would be computed; otherwise, the layer would be skipped. Unlike traditional early exit mechanisms that skip all subsequent layers, the mixtureof-depths method selectively skips certain layers, which can adaptively utilize the characteristics of different layers during generation.

## Links

- Previous part: [9.4.3 Algorithm-level Optimization (part 1)](/papers/llm-survey/9-4-3-algorithm-level-optimization-part-1.md)
- Next section: [9.5 Model Compression](/papers/llm-survey/9-5-model-compression.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
