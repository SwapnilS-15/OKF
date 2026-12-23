---
type: Paper Section
title: "9.4.2 System-level Optimization (part 3 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.2 System-level Optimization (part 3 of 3), p. 85."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.4 Analysis and Optimization for Model Inference", "9.4.2 System-level Optimization"]
pages: [85, 85]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=85"
    title: "A Survey of Large Language Models, p. 85"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.4.2 System-level Optimization (part 3 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.2 System-level Optimization · p. 85*

[p. 85]

fine-grained batching mechanism allows for handling more requests simultaneously, which is has the same effect as increasing the batch size. Furthermore, DeepSpeed-MII [986] introduces Dynamic SplitFuse, which splits the prefill stage into multiple iterations and allows simultaneous prefill and decoding in one computation, resulting in larger batches and higher inference throughput.

## Links

- Previous part: [9.4.2 System-level Optimization (part 2)](/papers/llm-survey/9-4-2-system-level-optimization-part-2.md)
- Next section: [9.4.3 Algorithm-level Optimization](/papers/llm-survey/9-4-3-algorithm-level-optimization-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
