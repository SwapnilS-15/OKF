---
type: Paper Section
title: "6.2.1 ICL Formulation"
description: "LLM Survey, 6 UTILIZATION › 6.2 In-Context Learning › 6.2.1 ICL Formulation, pp. 49–50."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.2 In-Context Learning", "6.2.1 ICL Formulation"]
pages: [49, 50]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=49"
    title: "A Survey of Large Language Models, pp. 49–50"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2.1 ICL Formulation

*A Survey of Large Language Models › 6 UTILIZATION › 6.2 In-Context Learning › 6.2.1 ICL Formulation · pp. 49–50*

[p. 49]

As stated in [55], ICL uses a formatted natural language prompt, consisting of the task description and/or a few task examples as demonstrations. Figure 14 presents an illustration of ICL. First, starting with a task description, a few examples are selected from the task dataset as demonstrations. Then, they are combined in a specific order to form natural language prompts with specially designed templates. Finally, the test instance is appended to the demonstration as the input for LLMs to generate the output. Based on task demonstrations, LLMs can recognize and perform a new task without explicit gradient update.

Formally, let Dk = {f(x1, y1), . . . , f(xk, yk)} represent a set of demonstrations with k examples, where f(xk, yk) is the prompt function that transforms the k-th task example into natural language prompts. Given the task description I, demonstration Dk, and a new input query xk+1, the prediction of the output yˆk+1 generated from LLMs can be

[p. 50]

formulated as follows:

where the actual answer yk+1 is left as a blank to be predicted by the LLM. Since the performance of ICL heavily relies on demonstrations, it is important to properly design them in the prompts. According to the construction process in Equation (11), we focus on three major aspects of formatting demonstrations in the prompts, including how to select examples that make up demonstrations, format each example into the prompt with the function f(·), and arrange demonstrations in a reasonable order.

A comprehensive review of ICL has been presented in the survey paper [50], and we suggest the readers referring to it for a more general, detailed discussion on this topic. Compared with this survey, we specially focus on the discussion of applying ICL to LLMs in two major aspects, i.e., demonstration design and the underlying mechanism of ICL. Also, ICL has a close connection with instruction tuning (discussed in Section 5.1) in that both utilize natural language to format the task or instances. However, instruction tuning needs to fine-tune LLMs for adaptation, while ICL only prompts LLMs for utilization. Furthermore, instruction tuning can enhance the ICL ability of LLMs to perform target tasks, especially in the zero-shot setting (only using task descriptions) [69].

## Links

- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Parent section: [6.2 In-Context Learning](/papers/llm-survey/6-2-in-context-learning.md)
- Previous section: [6.2 In-Context Learning](/papers/llm-survey/6-2-in-context-learning.md)
- Next section: [6.2.2 Demonstration Design](/papers/llm-survey/6-2-2-demonstration-design-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
