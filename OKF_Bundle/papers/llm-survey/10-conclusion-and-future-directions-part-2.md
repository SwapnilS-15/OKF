---
type: Paper Section
title: "10 CONCLUSION AND FUTURE DIRECTIONS (part 2 of 5)"
description: "LLM Survey, 10 CONCLUSION AND FUTURE DIRECTIONS (part 2 of 5), p. 97."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["10 CONCLUSION AND FUTURE DIRECTIONS"]
pages: [97, 97]
part: [2, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=97"
    title: "A Survey of Large Language Models, p. 97"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10 CONCLUSION AND FUTURE DIRECTIONS (part 2 of 5)

*A Survey of Large Language Models › 10 CONCLUSION AND FUTURE DIRECTIONS · p. 97*

[p. 97]

**Model Training.** For pre-training, it is essential to establish a data-centric infrastructure and training procedure for LLM optimization, which can effectively support a systematic process of data collection, data cleaning, data mixture, and data curriculum. Furthermore, it also calls for more flexible mechanisms of hardware support or resource schedule, so as to better organize and utilize the resources in a computing cluster. In practice, it is very challenging to pre-train capable LLMs, due to the huge compute consumption and the sensitivity to data quality and training tricks [78, 93]. Thus, it becomes particularly important to develop systemic, economical pre-training approaches for optimizing LLMs, e.g., predictable scaling [46] and proxy model training [59]. More training recipes or principles should be investigated and shared to reduce the potential risk of degradation or failure in large-scale model optimization. Although increasingly more model checkpoints and cleaned datasets have been released, there still lacks reproducible work on pre-training data preparation (e.g., detailed cleaning strategies) and data scheduling (e.g., data mixture and curriculum). Since it is very costly to pre-train a LLM from scratch, it is important to design suitable mechanisms for continually pre-training or fine-tuning the LLM based on publicly available model checkpoints (e.g., LLaMA [57] and Flan-T5 [69]). For this purpose, a number of technical issues have to be resolved, e.g., catastrophic forgetting and task specialization. Furthermore, it is also useful to develop effective tuning strategies that effectively inject or edit specific knowledge [674], e.g., correcting the outdated facts.

**Model Utilization.** Based on the natural language interface, prompting has become the prominent approach for using LLMs to solving various tasks. By combining task descriptions and demonstration examples into prompts, incontext learning (ICL) endows LLMs with the ability to perform well on new tasks, even outperforming full-data fine-tuned models in some cases. To enhance the ability of complex reasoning, advanced prompting techniques have been proposed, exemplified by the chain-of-thought (CoT) strategy, which includes the intermediate reasoning steps into prompts. Furthermore, planning is a promising approach for solving complex tasks, which iteratively invokes LLMs by leveraging tool use capacities. Despite these efforts, several basic problems related to prompting are still under-explored: why a good prompt can elicit the correct answer but a bad prompt cannot, how to reveal the working principles of advanced prompting methods (e.g., ICL and CoT) and further improve these existing approaches, and how to efficiently find the effective prompts for LLMs on specific tasks. Furthermore, from a practical perspective, it has become a fundamental challenge to reduce the inference

cost of LLMs, especially in large-scale deployment. Another popular research direction is retrieval-augmented generation, where retrieved contexts from supporting sources are included into prompts for task solving. It has been shown that retrieval augmentation can extend the knowledge boundary and improve the question answering capacity [454], but may suffer from the effectiveness of long context utilization by LLMs [949].

## Links

- Previous part: [10 CONCLUSION AND FUTURE DIRECTIONS (part 1)](/papers/llm-survey/10-conclusion-and-future-directions-part-1.md)
- Continues in: [10 CONCLUSION AND FUTURE DIRECTIONS (part 3)](/papers/llm-survey/10-conclusion-and-future-directions-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
