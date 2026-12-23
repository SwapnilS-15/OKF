---
type: Paper Section
title: "8.1.3 LLM for Recommender Systems (part 2 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.3 LLM for Recommender Systems (part 2 of 2), p. 73."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.3 LLM for Recommender Systems"]
pages: [73, 73]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=73"
    title: "A Survey of Large Language Models, p. 73"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.3 LLM for Recommender Systems (part 2 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.3 LLM for Recommender Systems · p. 73*

[p. 73]

**Remaining Issues.** Despite these efforts, there are still several challenges to address when applying LLMs in recommender systems. First, existing studies have shown that LLM-based recommendation models in zero/few-shot settings tend to perform worse than traditional ID-based recommenders [809, 810]. This indicates that LLMs might lack an understanding of personalized user behaviors and domain-specific collaborative semantics. Although instruction tuning alleviates this issue to some extent [355, 812], it can’t fully reduce the semantic gap between LLMs and recommender systems, and also suffers from high tuning costs. Furthermore, recommender systems prioritize minimizing inference latency to enhance users’ experience in low-resourced environments (e.g., phones), which poses a challenge to LLMs’ inference speed as well as memory overhead. Therefore, it is important to explore improvement techniques, such as efficient tuning and quantization methods, to deploy LLMs efficiently and effectively in real-world recommender systems. In addition, existing LLMs have limited capacities in long context modeling, make it difficult to process the huge amount of user-item interaction data. Improved context length extension and context information utilization approaches should be developed to improve the modeling capacities of LLMs in long interaction sequences.

## Links

- Previous part: [8.1.3 LLM for Recommender Systems (part 1)](/papers/llm-survey/8-1-3-llm-for-recommender-systems-part-1.md)
- Next section: [8.1.4 Multimodal Large Language Model](/papers/llm-survey/8-1-4-multimodal-large-language-model-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
