---
type: Paper Section
title: "9.8.4 Extended Discussion"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.4 Extended Discussion, p. 96."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.8 Complex Reasoning", "9.8.4 Extended Discussion"]
pages: [96, 96]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=96"
    title: "A Survey of Large Language Models, p. 96"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.8.4 Extended Discussion

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.4 Extended Discussion · p. 96*

[p. 96]

In the preceding discussions, we have introduced the long CoT reasoning in technical detail. Actually, it can be considered a specific approach to achieve test-time scaling (a.k.a., inference-time scaling), which is the focus of this subsection.

From a broader perspective, test-time scaling encompasses various approaches that enhance model performance by increasing the outputs or computations from LLMs. In this way, many methods can be considered test-time scaling techniques. For example, Self-Consistency [429] generates multiple responses and then aggregates the solutions using majority vote, resulting in higher inference costs due to the increased number of rollouts. Additionally, planning techniques (Section 6.4) and their agentic instantiations (Section 9.2) can also be considered test-time scaling approaches, as they involve prompting LLMs multiple times and utilizing tools or memory components. Therefore, the essence of test-time scaling is to trade additional inference costs for performance gains. Unlike previous approaches, long CoT reasoning directly searches for solutions within the natural language space, notably within a single response.

When comparing different test-time scaling methods, two critical factors require careful examination: token efficiency (the performance improvement per token cost) and performance ceiling (the maximum attainable performance). Research has shown that scaling test-time computation can effectively enhance model performance [1070, 1080] through the use of simple aggregation methods or specially trained models, though token efficiency may vary. Overall, scaling RL training tends to exhibit higher token efficiency compared to existing test-time scaling methods [1070]. Additionally, both heuristic methods and supervised fine-tuning often exhibit a relatively limited performance ceiling that cannot be substantially elevated once scaling reaches a certain level [1067, 1080]. In contrast, scaling RL training can lead to continuous performance improvements in reasoning models as training time increases. For example, DeepSeek-R1-Zero demonstrates a consistent upward trend in performance even after more than 8,000 training steps [1070].

These scaling effects are crucial for solving complex tasks. Notably, a potential advantage of long CoT reasoning models is that they make it feasible to develop expert-level models in specialized domains or for specific tasks, which could significantly impact the advancement of scientific research challenges. Moreover, as inference methods and hardware techniques improve, the deployment and use cost of these models will be significantly reduced, enhancing the contribution of these highly intelligent models to realworld applications. Additionally, addressing security issues in long CoT reasoning models is crucial. Given their unique reasoning mode, specialized alignment strategies should be developed to ensure safer use of these models.

## Links

- Parent section: [9.8 Complex Reasoning](/papers/llm-survey/9-8-complex-reasoning.md)
- Previous section: [9.8.3 Training Methods](/papers/llm-survey/9-8-3-training-methods-part-2.md)
- Next section: [10 CONCLUSION AND FUTURE DIRECTIONS](/papers/llm-survey/10-conclusion-and-future-directions-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
