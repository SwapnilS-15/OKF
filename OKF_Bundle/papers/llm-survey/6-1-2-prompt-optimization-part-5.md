---
type: Paper Section
title: "6.1.2 Prompt Optimization (part 5 of 5)"
description: "LLM Survey, 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization (part 5 of 5), p. 49."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.1 Prompting", "6.1.2 Prompt Optimization"]
pages: [49, 49]
part: [5, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=49"
    title: "A Survey of Large Language Models, p. 49"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.2 Prompt Optimization (part 5 of 5)

*A Survey of Large Language Models › 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization · p. 49*

[p. 49]

• Prompt transferring with scarce data. Supervised learning approaches demand in sufficient training data to learn optimal continuous prompts, which may not work well in data-scarce domains and tasks. To address this problem, SPoT [478] proposes a prompt-based transfer learning approach, which first learns a single continuous prompt for several representative source tasks and then uses this prompt to initialize the prompt for a target task. However, this approach leverages the same prompt for solving all instances of the target task. For a single task, even a welllearned prompt may not be suitable for all the data instances from a large population. To address this issue, an improved method [479] designs an adaptive attention mechanism during the prompt transfer process to derive the target prompts, considering both task- and instance-level information. The prompt transfer paradigm can leverage the knowledge of data-sufficient source tasks encoded in source prompts for solving data-scarce target tasks.

## Links

- Previous part: [6.1.2 Prompt Optimization (part 4)](/papers/llm-survey/6-1-2-prompt-optimization-part-4.md)
- Next section: [6.2 In-Context Learning](/papers/llm-survey/6-2-in-context-learning.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
