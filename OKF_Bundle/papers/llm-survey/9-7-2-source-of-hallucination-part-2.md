---
type: Paper Section
title: "9.7.2 Source of Hallucination (part 2 of 2)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.2 Source of Hallucination (part 2 of 2), p. 91."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.7 Hallucination", "9.7.2 Source of Hallucination"]
pages: [91, 91]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=91"
    title: "A Survey of Large Language Models, p. 91"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.7.2 Source of Hallucination (part 2 of 2)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.2 Source of Hallucination · p. 91*

[p. 91]

• Prompt design. Prompting has become the primary way for using LLMs to solve downstream tasks. However, inappropriate prompt design can cause the model to overlook or misunderstand important information, leading to incorrect or irrelevant content [1044]. Recent studies have shown that the readability, format, and concreteness of user instructions would impact the model’s output [1049]. For instance, the use of complex words or long phrases in the prompt reduces the readability, which makes LLMs more difficult to understand the real intentions of user instruction, thereby increasing the chance of hallucination. Additionally, non-standard expressions or abstract concepts can also exacerbate hallucinations.

• Decoding strategy. To improve the diversity of the generated content, multiple random sampling strategies are introduced (e.g., beam search, top-p sampling). However, increasing diversity also brings a higher likelihood of generating hallucinated content. For example, increasing the temperature t (Equation 10) will result in a more uniform token probability distribution, which potentially leads to more hallucinations, since low-frequency yet irrelevant words would be assigned a higher probability for generation in this setting.

## Links

- Previous part: [9.7.2 Source of Hallucination (part 1)](/papers/llm-survey/9-7-2-source-of-hallucination-part-1.md)
- Next section: [9.7.3 Hallucination Detection](/papers/llm-survey/9-7-3-hallucination-detection.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
