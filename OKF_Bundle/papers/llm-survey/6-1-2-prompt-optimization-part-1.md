---
type: Paper Section
title: "6.1.2 Prompt Optimization (part 1 of 5)"
description: "LLM Survey, 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization (part 1 of 5), pp. 46–47."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.1 Prompting", "6.1.2 Prompt Optimization"]
pages: [46, 47]
part: [1, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=46"
    title: "A Survey of Large Language Models, pp. 46–47"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.2 Prompt Optimization (part 1 of 5)

*A Survey of Large Language Models › 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization · pp. 46–47*

[p. 46]

Although manually creating task prompts is more intuitive, it is time consuming and, more importantly, models are highly sensitive to the crafted prompts—improper prompts will lead to low task performance (as shown in Table 17). Therefore, a large body of studies propose automatic optimization approaches for discrete prompts and continuous prompts to achieve the optimal performance [404, 413]. In this part, we will detail these studies from two perspectives, i.e., discrete prompts and continuous prompts.

**Discrete Prompt Optimization.** Discrete prompt is typically composed of a sequence of natural language tokens. Despite that the form is simple and flexible, optimizing prompts in discrete space is a challenging problem due to the combinatorial huge search space. To automatically search effective prompts for downstream tasks, existing studies propose a wide spectrum of discrete prompt optimization approaches, which are detailed as follows.

• Gradient-based approaches. This kind of approaches aims to optimize the prompt search process by maximizing the output likelihood via gradient update [413, 458–461].

[p. 47]

TABLE 12: A collection of useful tips for designing prompts that are collected from online notes [446–449] and experiences from our authors, where we also show the related ingredients and principles (introduced in Section 6.1.1). We abbreviate principles as Prin. and list the IDs of the related principles for each prompt. ⃝1 : expressing the task goal clearly; ⃝2 : decomposing into easy, detailed sub-tasks; ⃝3 : providing few-shot demonstrations; ⃝4 : utilizing model-friendly format.

| Ingredient Collected Prompts | Prin. |
| --- | --- |
| T1. Make your prompt as detailed as possible, e.g., "Summarize the article into a short paragraph within 50 words. The major | ⃝1 |
| Task Description storyline and conclusion should be included, and the unimportant details can be omitted." |  |
| T2. It is helpful to let the LLM know that it is an expert with a prefixed prompt, e.g., "You are a sophisticated expert in the | ⃝1 |
| domain ofcompute science." |  |
| T3. Tell the model more what it should do, but not what it should not do. | ⃝1 |
| T4. To avoid the LLM to generate too long output, you can just use the prompt: "Question: Short Answer: ". Besides, you can | ⃝1 |
| also use the following suffixes, "in a or afew words", "in one oftwo sentences". |  |

## Links

- Continues in: [6.1.2 Prompt Optimization (part 2)](/papers/llm-survey/6-1-2-prompt-optimization-part-2.md)
- Parent section: [6.1 Prompting](/papers/llm-survey/6-1-prompting.md)
- Previous section: [6.1.1 Prompt Creation](/papers/llm-survey/6-1-1-prompt-creation-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
