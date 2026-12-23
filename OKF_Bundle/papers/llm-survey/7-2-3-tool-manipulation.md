---
type: Paper Section
title: "7.2.3 Tool Manipulation"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.2 Advanced Ability › 7.2.3 Tool Manipulation, pp. 62–63."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.2 Advanced Ability", "7.2.3 Tool Manipulation"]
pages: [62, 63]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=62"
    title: "A Survey of Large Language Models, pp. 62–63"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.2.3 Tool Manipulation

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.2 Advanced Ability › 7.2.3 Tool Manipulation · pp. 62–63*

[p. 62]

When solving complex problems, LLMs can turn to external tools if they determine it is necessary. By encapsulating available tools with API calls, existing work has involved a variety of external tools, e.g., search engine [81], calculator [80], and compiler [436], to enhance the performance of LLMs on several specific tasks. Recently, OpenAI has supported the use of plugins in ChatGPT [667], which can equip LLMs with broader capacities beyond language modeling. For example, the web browser plugin enables ChatGPT to access fresh information. Further, incorporating thirdparty plugins is particularly key for creating a prosperous ecosystem of applications based on LLMs.

To examine the ability of tool manipulation, existing work mostly adopts complex reasoning tasks for evaluation, such as mathematical problem solving (e.g., GSM8k [198] and SVAMP [594]) or knowledge question answering (e.g., TruthfulQA [558]), where the successful utilization of tools is very important for enhancing the required skills that LLMs are incapable in (e.g., numerical calculation). In this way, the evaluated performance on these tasks can reflect the ability of LLMs in tool manipulation. To teach LLMs to utilize tools, existing studies add exemplars using tools in context to elicit LLMs [436], or fine-tune LLMs on simulated data about tool utilization [80, 695]. It has been found that with the help of tools, LLMs become more capable of handling the issues that they are not good at, e.g., equation calculation and answering timely questions [80, 441]. However, as the number of available tools increases, the limited context length of LLMs may pose challenges in describing and demonstrating extensive tool APIs. To address this issue, existing work retrieves the usage of relevant tools, or encoding tool information as tokens within the embedding space [704–706].

In addition to existing tools developed by humans, LLMs possess the capability to make their own tools for specific tasks autonomously [707]. This enables the models to independently explore and manipulate these self-created tools, thereby expanding their potential for autonomous exploration in solving a wide range of real-world tasks.

[p. 63]

Summary. The above three abilities are of great value to the practical performance of LLMs: conforming to human values and preferences (human alignment), acting properly in real-world scenarios (interaction with the external environment), and expanding the ability scope (tool manipulation). In addition to the above three advanced abilities, LLMs might also show other abilities that are specially related to some tasks (e.g., data annotation [488]) or learning mechanisms (e.g., self-improvement [708]). It will be an open direction to discover, measure and evaluate these newly emerging abilities, so as to better utilize and improve LLMs.

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Topic: [TruthfulQA](/topics/truthfulqa.md)
- Parent section: [7.2 Advanced Ability](/papers/llm-survey/7-2-advanced-ability.md)
- Previous section: [7.2.2 Interaction with External Environment](/papers/llm-survey/7-2-2-interaction-with-external-environment.md)
- Next section: [7.3 Benchmarks and Evaluation Approaches](/papers/llm-survey/7-3-benchmarks-and-evaluation-approaches.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
