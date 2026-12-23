---
type: Paper Section
title: "9.7.3 Hallucination Detection"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.3 Hallucination Detection, pp. 91–92."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.7 Hallucination", "9.7.3 Hallucination Detection"]
pages: [91, 92]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=91"
    title: "A Survey of Large Language Models, pp. 91–92"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.7.3 Hallucination Detection

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.3 Hallucination Detection · pp. 91–92*

[p. 91]

To effectively detect the hallucinated content, existing work mainly adopts three approaches, namely model-based, uncertainty-based and tool-based methods.

**Model-based Methods.** Due to the powerful language capabilities and rich world knowledge, existing work extensively adopts powerful LLMs to detect hallucinations from the model-generated text. In this approach, hallucination detection can be considered as a normal text task that requires prompt formulation. To facilitate the research in this line, HaluEval [604] introduces a comprehensive dataset of model-generated and human-annotated hallucinated samples to evaluate how well LLMs can identify such instances, and they empirically show specific prompting strategies such as CoT can effectively improve the model’s accuracy in detecting hallucinations. Furthermore, research work proposes to decompose the hallucination detection into two subtasks: first, extract factual statements, and then assess whether each statement is hallucinated or not [1044, 1050].

**Uncertainty-based Methods.** Recent studies suggest that the occurrence of hallucinations in LLMs may be related to the uncertainty of their outputs [1051]. Based on such

[p. 92]

assumptions, a series of works propose detecting hallucinations by assessing the uncertainty of model-generated content. Some research work focuses on the internal features of LLMs, such as token probability and logits. For key concepts in the generated text, a lower token probability indicates a higher uncertainty, which represents an increased likelihood of hallucination [1052]. Other research efforts evaluate the uncertainty by examining the consistency of the models’ responses. For instance, SelfCheckGPT [1051] lets LLMs answer the same questions multiple times to judge whether the generated answers are consistent or not. Another alternative way requires LLMs to reconstruct the input questions based on the responses and then check the consistency between the generated and original questions [1053].

**Tool-based Methods.** LLMs can detect hallucinations by calling external tools to verify the model-generated content. Typically, the model’s output contains various segments of factual knowledge, which can be broken down into finegrained factual statements. FActScore [1054] refers to knowledge sources like search engines to verify these statements. FacTool [1055] further proposes to use a series of external verification tools such as calculators and code interpreters to check different types of text. In addition, HaluAgent [1056] proposes an agent framework to employ smaller open-source models for hallucination detection. With the assistance of tools like search engines and calculators, HaluAgent enables 7B-size models to achieve comparable performance as GPT-4 in hallucination detection.

## Links

- Topic: [Hallucination](/topics/hallucination.md)
- Parent section: [9.7 Hallucination](/papers/llm-survey/9-7-hallucination.md)
- Previous section: [9.7.2 Source of Hallucination](/papers/llm-survey/9-7-2-source-of-hallucination-part-2.md)
- Next section: [9.7.4 Hallucination Mitigation](/papers/llm-survey/9-7-4-hallucination-mitigation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
