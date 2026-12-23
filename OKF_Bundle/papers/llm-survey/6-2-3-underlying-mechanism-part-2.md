---
type: Paper Section
title: "6.2.3 Underlying Mechanism (part 2 of 2)"
description: "LLM Survey, 6 UTILIZATION › 6.2 In-Context Learning › 6.2.3 Underlying Mechanism (part 2 of 2), p. 52."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.2 In-Context Learning", "6.2.3 Underlying Mechanism"]
pages: [52, 52]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=52"
    title: "A Survey of Large Language Models, p. 52"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2.3 Underlying Mechanism (part 2 of 2)

*A Survey of Large Language Models › 6 UTILIZATION › 6.2 In-Context Learning › 6.2.3 Underlying Mechanism · p. 52*

[p. 52]

As discussed in a recent study [495], LLMs exhibit the abilities of both task recognition and task learning in ICL, but the two abilities seem to be possessed with different model scales. As shown in the experiments [495], the ability of task recognition is easier to obtain, and even a small LM with only 350M parameters can exhibit this ability, while task learning can only emerge for LLMs with at least 66B parameters. Another study [501] also supports this finding with specially designed experiments. They set up the tasks with flipped and semantically unrelated labels in the experiment, which require task learning when performing ICL. The results suggest that small LMs tend to disregard the labels and mainly depend on their prior knowledge to accomplish the task, while LLMs have the ability to surpass their prior knowledge and acquire new knowledge from demonstrations, resulting in better outcomes. Furthermore, to improve the task learning ability, Meta-In-Context Learning [502] proposes to include multiple related tasks instead of just a single one in the prompt. In addition, Symbol Tuning [503] fine-tunes LLMs on demonstrations with semantically unrelated labels (e.g., foo/bar instead of positive/negative for sentiment analysis), forcing LLMs to learn the task from demonstrations instead of relying on prior knowledge.

## Links

- Previous part: [6.2.3 Underlying Mechanism (part 1)](/papers/llm-survey/6-2-3-underlying-mechanism-part-1.md)
- Next section: [6.3 Chain-of-Thought Prompting](/papers/llm-survey/6-3-chain-of-thought-prompting.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
