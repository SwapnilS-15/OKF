---
type: Paper Section
title: "7.1.3 Complex Reasoning (part 3 of 3)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.3 Complex Reasoning (part 3 of 3), p. 61."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.1 Basic Ability", "7.1.3 Complex Reasoning"]
pages: [61, 61]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=61"
    title: "A Survey of Large Language Models, p. 61"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.1.3 Complex Reasoning (part 3 of 3)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.3 Complex Reasoning · p. 61*

[p. 61]

• Numerical computation. For complex reasoning tasks, LLMs still face difficulties in the involved numerical computation, especially for the symbols that are seldom encountered during pre-training, such as arithmetic with large numbers [49, 679, 692]. To tackle this issue, a direct way is to tune LLMs on synthesized arithmetic problems [359, 693]. Also, a surge of studies improve the numerical computation performance by tracing intermediate calculation steps in training and inference stages [359, 678, 694], e.g., scratchpad tracing. In addition, existing work [80] has also incorporated external tools (e.g., calculator), especially for handling arithmetic operations. More recently, ChatGPT has provided a plugin mechanism to use external tools [667]. In this way, LLMs need to learn how to properly manipulate the tools. For this purpose, researchers have augmented the examples using tools (even the LLM itself) for tuning the LLM [80, 695], or devised instructions and exemplars for in-context learning [436]. In addition to the aid of external tools, recent studies find that tokenizing digits into individual tokens (e.g., LLaMA and Galactica tokenizers) is a useful approach to enhancing the inherent arithmetic ability of LLMs [359, 692]. One possible explanation is that subword tokenization techniques can result in inconsistent sequences when tokenizing numbers. For instance, with a subword tokenizer the integer 7481 may be tokenized as 7 481, while 74815 may be tokenized as 748 15 (the same numerical substrings with different splits) [359]. As a comparison, digit-based tokenization for numbers can avoid such an inconsistency, thus likely improving the numerical computation ability of LLMs.

Numerical Computation

LLMs face difficulties in numerical computation, especially for the symbols that are seldom encountered during pre-training. In addition to using mathematical tools, tokenizing digits into individual tokens is also an effective design choice for improving the arithmetic ability of LLMs.

## Links

- Previous part: [7.1.3 Complex Reasoning (part 2)](/papers/llm-survey/7-1-3-complex-reasoning-part-2.md)
- Next section: [7.2 Advanced Ability](/papers/llm-survey/7-2-advanced-ability.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
