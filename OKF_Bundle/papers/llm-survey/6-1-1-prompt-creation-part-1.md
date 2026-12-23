---
type: Paper Section
title: "6.1.1 Prompt Creation (part 1 of 3)"
description: "LLM Survey, 6 UTILIZATION › 6.1 Prompting › 6.1.1 Prompt Creation (part 1 of 3), pp. 44–45."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.1 Prompting", "6.1.1 Prompt Creation"]
pages: [44, 45]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=44"
    title: "A Survey of Large Language Models, pp. 44–45"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.1 Prompt Creation (part 1 of 3)

*A Survey of Large Language Models › 6 UTILIZATION › 6.1 Prompting › 6.1.1 Prompt Creation · pp. 44–45*

[p. 44]

The process of manually creating a suitable prompt is also called prompt engineering [445, 446]. A well-designed prompt is very helpful to elicit the abilities of LLMs for accomplishing specific tasks. In this part, we will first introduce the key components of prompts and discuss several principles for prompt design. Then, we evaluate ChatGPT with different prompts to show the results on several representative tasks. We are aware that there have been several existing papers [446, 447] and websites [448–450] that present the suggestions and guidelines to design good prompts. As a comparison, we mainly aim to discuss the key factors (ingredients and principles) that are useful for prompt creation, and provide experimental results and analysis on popular tasks as the reference to the beginners.

**Key Ingredients.** Typically, there are four key ingredients that depict the functionality of a prompt for eliciting the abilities of LLMs to complete the tasks, including task description, input data, contextual information, and prompt style. To have an intuitive understanding of our discussion, we also present three prompt examples for question answering, meta-review generation, and text-to-SQL in Table 13.

• Task description. A task description is typically a specific instruction that LLMs are expected to follow. In general, one should clearly describe the task goal in natural language. For the tasks with special input or output format, detailed clarifications are often needed, and one can further utilize keywords to highlight the special settings for better guiding LLMs in task completion.

• Input data. In common cases, it is straightforward to describe input data (e.g., an instance to be responded by LLMs) in natural language. For special input data, such as knowledge graph and table, it is necessary to apply an appropriate and convenient way to make them readable for LLMs. For structured data, linearization is commonly used to transform the original records (e.g., knowledge triples) into sequences [451] due to the simplicity. Further, the programming language (e.g., executable code) has also been utilized to formulate the structured data, which can

33. https://github.com/tloen/alpaca-lora

34. https://github.com/huggingface/peft

[p. 45]

TABLE 11: Typical LLM utilization methods and their key points for ICL, CoT, and planning. Note that the key points only highlight the most important technical contribution.

| Approach | Representative Work | Key Point |
| --- | --- | --- |
| In-context | KATE [420] EPR [421] SG-ICL [422] | Demonstration selection (similar; k-NN) Demonstration selection (dense retrieval; constrative learning) Demonstration selection (LLM as the demonstration generator) |
| Learning (ICL) | APE [423] Structured Prompting [424] GlobalE & LocalE [425] | Demonstration format (automatic generation & selection) Demonstration format (grouped context encoding; rescaled attention) Demonstration order (entropy-based metric; probing set generation with LLM) |
| Chain-of-thought | Complex CoT [426] Auto-CoT [427] Selection-Inference [428] | Demonstration (complexity-based selection) Demonstration (automatic generation) Generation (alternate between selection and inference) |
| Prompting (CoT) | Self-consistency [429] DIVERSE [430] Rationale-augmented ensembles [431] | Generation (diverse paths; self-ensemble) Generation (diverse paths); Verification (step-wise voting) Generation (rationale sampling) |
| Planning | Least-to-most prompting [432] DECOMP [433] PS [434] Faithful CoT [435] PAL [436] HuggingGPT [437] AdaPlanner [438] TIP [439] RAP [440] ChatCoT [441] ReAct [442] Reflexion [443] Tree of Thoughts [444] | Plan generation (text-based; problem decomposition) Plan generation (text-based; problem decomposition) Plan generation (text-based) Plan generation (code-based) Plan generation (code-based; Python) Plan generation (code-based; models from HuggingFace) Plan refinement (skill memory) Feedback acquisition (visual perception) Feedback acquisition (LLM as the world model); Plan refinement (Monte Carlo Tree Search) Feedback acquisition (tool); Plan refinement (conversation between LLM and tools) Feedback acquisition (tool); Plan refinement (synergizing reasoning and acting) Feedback acquisition (text-based self-reflection); Plan refinement (dynamic memory) Feedback acquisition (vote comparison); Plan refinement (tree-based search) |

also support using external tools (e.g., program executor) to produce the precise results [452, 453].

## Links

- Continues in: [6.1.1 Prompt Creation (part 2)](/papers/llm-survey/6-1-1-prompt-creation-part-2.md)
- Parent section: [6.1 Prompting](/papers/llm-survey/6-1-prompting.md)
- Previous section: [6.1 Prompting](/papers/llm-survey/6-1-prompting.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
