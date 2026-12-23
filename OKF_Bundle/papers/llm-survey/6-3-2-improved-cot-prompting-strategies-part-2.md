---
type: Paper Section
title: "6.3.2 Improved CoT Prompting Strategies (part 2 of 2)"
description: "LLM Survey, 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.2 Improved CoT Prompting Strategies (part 2 of 2), p. 53."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.3 Chain-of-Thought Prompting", "6.3.2 Improved CoT Prompting Strategies"]
pages: [53, 53]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=53"
    title: "A Survey of Large Language Models, p. 53"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.3.2 Improved CoT Prompting Strategies (part 2 of 2)

*A Survey of Large Language Models › 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.2 Improved CoT Prompting Strategies · p. 53*

[p. 53]

• Graph-structured reasoning. Although the tree structure facilitates parallel reasoning, it also imposes restrictions on the reasoning process. With more complex topological structures, graphs offer greater flexibility in reasoning, enabling the characterization of more intricate relationships and interactions. For instance, Graph of Thoughts (GoT) [519, 520] conceptualizes the reasoning process as an arbitrary graph, where vertices denote intermediate thoughts and edges denote the interdependence between these thoughts. Compared with ToT, it can further utilize thoughts from other reasoning paths when generating new thoughts. However, such an approach requires a large number of interactions

with LLMs, making the thought exploration process highly inefficient. To reduce potentially meaningless thought exploration, XoT [521] further proposes to guide the search of thoughts with pre-trained policy and value networks.

## Links

- Previous part: [6.3.2 Improved CoT Prompting Strategies (part 1)](/papers/llm-survey/6-3-2-improved-cot-prompting-strategies-part-1.md)
- Next section: [6.3.3 Further Discussion on CoT Prompting](/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
