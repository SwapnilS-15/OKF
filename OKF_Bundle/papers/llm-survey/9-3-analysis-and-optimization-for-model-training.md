---
type: Paper Section
title: "9.3 Analysis and Optimization for Model Training"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training, p. 81."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.3 Analysis and Optimization for Model Training"]
pages: [81, 81]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=81"
    title: "A Survey of Large Language Models, p. 81"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.3 Analysis and Optimization for Model Training

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.3 Analysis and Optimization for Model Training · p. 81*

[p. 81]

In Section 4.3, we have introduced basic techniques for training LLMs. As the scale of model parameters and data continues to expand, efficiently training larger models with limited computational resources has become a critical technical challenge in the development of LLMs. This challenge primarily encompasses two technical issues: firstly, how to optimize memory usage when loading and processing models across GPU clusters, and secondly, how to maintain or improve training efficiency as models scale. Next, we will conduct quantitative analyses and introduce advanced training techniques addressing the two aforementioned issues.

**Alignment with Human Sociality.** LLM-based agents can be conceptualized as individual entities, with the emergence of sociability resulting from the interaction among these agents. Autonomous agents often assume specific roles such as coders or researchers, making role-playing a vital capability for agents to solve downstream tasks [972]. However, LLMs, typically trained on web corpora, face difficulties in accurately mimicking roles that are infrequently discussed online or are emergent. They also lack self-awareness in conversational scenarios due to inadequate modeling of human cognitive psychology. Thus, it is imperative to develop improved agent technique, including both training methods and architectures, to better align LLMs with human preferences and enhance their role-playing abilities.

**Capability Extension.** LLM-based agents, similar to humans, require advanced capabilities (e.g., tool learning) to fulfill complex functions or tasks, which might be beyond their capacity scope. To address this issue, tool use has become a widely-used approach to enhancing LLMs’ capacities in various complex tasks. For example, when answering informative user questions, they use search engines to retrieve information from the internet. However, the quality and quantity of existing available tools impose limitations on their accessibility and comprehensiveness. And it would become more difficult for LLM-based agents to use such limited tools when interacting with dynamic and changing environments. In addition, as the scale of tools expands, the compatibility and extensibility between the agents and tools must be further improved to facilitate complex task resolution.

## Links

- Parent section: [9 ADVANCED TOPICS](/papers/llm-survey/9-advanced-topics.md)
- Subsection: [9.3.1 Estimation of Training Memory Consumption](/papers/llm-survey/9-3-1-estimation-of-training-memory-consumption.md)
- Subsection: [9.3.2 Memory Optimization Methods](/papers/llm-survey/9-3-2-memory-optimization-methods.md)
- Subsection: [9.3.3 Efficiency Optimization Methods](/papers/llm-survey/9-3-3-efficiency-optimization-methods.md)
- Previous section: [9.2.3 Discussion](/papers/llm-survey/9-2-3-discussion.md)
- Next section: [9.3.1 Estimation of Training Memory Consumption](/papers/llm-survey/9-3-1-estimation-of-training-memory-consumption.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
