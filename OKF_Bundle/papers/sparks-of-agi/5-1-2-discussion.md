---
type: Paper Section
title: "5.1.2 Discussion"
description: "Sparks of AGI, 5 Interaction with the world › 5.1 Tool use › 5.1.2 Discussion, p. 49."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.1 Tool use", "5.1.2 Discussion"]
pages: [49, 49]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=49"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 49"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.2 Discussion

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.1 Tool use › 5.1.2 Discussion · p. 49*

[p. 49]

The examples in this section show that GPT-4 is capable of both identifying and using external tools on its own in order to improve its performance. It is able to reason about which tools it needs, effectively parse the output of these tools and respond appropriately (i.e., interact with them appropriately), all without any specialized training or fine-tuning.

We now note a few limitations. First, GPT-4 still requires a prompt that specifies it is allowed or expected to use external tools. In the absence of such a prompt, its performance is limited by the weaknesses inherent in LLMs (e.g., weak symbolic manipulation, limited current world knowledge, Figure 5.1). Second, even with access to tools, GPT-4 is not always able to reason about when it should use them and when it should simply respond based on its own parametric knowledge, e.g., it still used a search engine when we asked for the capital of France (not shown), even though it could certainly answer correctly without the search results. Third, the zoo example revealed a repeated error pattern, while Figure 5.7 was an example of failure to use unusual tools. However, in both of these cases, GPT-4 was able to fix the problem after receiving a response from the environment (either the command line or the user), yet another example of its power of interactivity. As we noted throughout, ChatGPT was unable to perform at a similar level of interactivity, often ignoring the tools or their responses, and preferring generic answers.

## Links

- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Parent section: [5.1 Tool use](/papers/sparks-of-agi/5-1-tool-use.md)
- Previous section: [5.1.1 Using multiple tools to solve more complex tasks](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-4.md)
- Next section: [5.2 Embodied Interaction](/papers/sparks-of-agi/5-2-embodied-interaction.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
