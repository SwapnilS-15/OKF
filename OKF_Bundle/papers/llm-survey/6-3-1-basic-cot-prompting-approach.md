---
type: Paper Section
title: "6.3.1 Basic CoT Prompting Approach"
description: "LLM Survey, 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.1 Basic CoT Prompting Approach, p. 52."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.3 Chain-of-Thought Prompting", "6.3.1 Basic CoT Prompting Approach"]
pages: [52, 52]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=52"
    title: "A Survey of Large Language Models, p. 52"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.3.1 Basic CoT Prompting Approach

*A Survey of Large Language Models › 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.1 Basic CoT Prompting Approach · p. 52*

[p. 52]

CoT prompting is first proposed as an extension of ICL [33], which augments each demonstration ⟨input, output⟩ as ⟨input, CoT, output⟩. A CoT is a series of intermediate reasoning steps for connecting the input and output. With these augmented demonstrations, LLMs can follow them to generate CoTs and the answer for a new input. However, unlike ⟨input, output⟩ pairs in ICL, CoTs are difficult to obtain and usually require human annotation. Fortunately, it has been found that LLMs can be triggered to generate CoTs through simple instructions like “Let’s think step by step.” [507], making CoT prompting easy to use. There are also alternative magic prompts that can elicit the ability of CoT reasoning and further improve the performance of LLMs, such as “Take a deep breath and work on this problem step-by-step.” [470].

As illustrated in Figure 15, the generation process of CoT follows a chain structure in the basic CoT prompting approach, where LLMs generate CoTs step by step. Typically, CoT takes the format of natural language text. However, textual CoTs may not work well on complex tasks

that require rigorous logic for reasoning. Considering this, some work uses code [508, 509] due to its structured and precise nature. Furthermore, the authors in [510] propose to dynamically select text or code as the format of CoTs to combine their advantages.

## Links

- Topic: [Chain-of-thought (CoT) prompting](/topics/chain-of-thought-prompting.md)
- Topic: [Code generation](/topics/code-generation.md)
- Parent section: [6.3 Chain-of-Thought Prompting](/papers/llm-survey/6-3-chain-of-thought-prompting.md)
- Previous section: [6.3 Chain-of-Thought Prompting](/papers/llm-survey/6-3-chain-of-thought-prompting.md)
- Next section: [6.3.2 Improved CoT Prompting Strategies](/papers/llm-survey/6-3-2-improved-cot-prompting-strategies-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
