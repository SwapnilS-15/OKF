---
type: Paper Section
title: "6.1.2 Prompt Optimization (part 2 of 5)"
description: "LLM Survey, 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization (part 2 of 5), p. 47."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.1 Prompting", "6.1.2 Prompt Optimization"]
pages: [47, 47]
part: [2, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=47"
    title: "A Survey of Large Language Models, p. 47"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.2 Prompt Optimization (part 2 of 5)

*A Survey of Large Language Models › 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization · p. 47*

[p. 47]

| I1. For the question required factual knowledge, it is useful to first retrieve relevant documents via the search engine, and Input Data then concatenate them into the prompt as reference. | ⃝4 |
| --- | --- |
| I2. To highlight some important parts in your prompt, please use special marks, e.g., quotation ("") and line break (\\n). You | ⃝4 |
| can also use both of them for emphasizing. |  |
| C1. For complex tasks, you can clearly describe the required intermediate steps to accomplish it, e.g., "Please answer the | ⃝2 |
| Contextual Information question step by step as: Step 1 - Decompose the question into several sub-questions, ···" |  |
| C2. If you want LLMs to provide the score for a text, it is necessary to provide a detailed description about the | ⃝1 |
| scoring standard with examples as reference. |  |
| C3. When LLMs generate text according to some context (e.g., making recommendations according to purchase history), | ⃝2 |
| instructing them with the explanation about the generated result conditioned on context is helpful to improve the quality |  |
| of the generated text. |  |
| C4. An approach similar to tree-of-thoughts but can be done in one prompt: e.g., Imagine three different experts are answering | ⃝2 |
| this question. All experts will write down one step oftheir thinking, then share it with the group ofexperts. Then all experts will go on |  |
| to the next step, etc. Ifany expert realizes they're wrong at any point then they leave. The question is |  |
| D1. Well-formatted in-context exemplars are very useful, especially for producing the outputs with complex formats. | ⃝3 |
| D2. For few-shot chain-of-thought prompting, you can also use the prompt "Let's think step-by-step", and the few-shot | ⃝1 ⃝3 |
| examples should be separated by "\\n" instead of full stop. |  |
| D3. You can also retrieve similar examples in context to supply the useful task-specific knowledge for LLMs. To retrieve | ⃝3 ⃝4 |
| Demonstration more relevant examples, it is useful to first obtain the answer of the question, and then concatenate it with the question for |  |
| retrieval. |  |
| D4. The diversity of the in-context exemplars within the prompt is also useful. If it is not easy to obtain diverse questions, | ⃝3 |
| you can also seek to keep the diversity of the solutions for the questions. |  |
| D5. When using chat-based LLMs, you can decompose in-context exemplars into multi-turn messages, to better match the | ⃝3 |
| human-chatbot conversation format. Similarly, you can also decompose the reasoning process of an exemplars into multi-turn |  |
| conversation. |  |
| D6. Complex and informative in-context exemplars can help LLMs answer complex questions. | ⃝3 |
| D7. As a symbol sequence can typically be divided into multiple segments (e.g., i1,i2,i3 -→ i1,i2 and i2,i3), the preceding | ⃝2 ⃝3 |
| ones can be used as in-context exemplars to guide LLMs to predict the subsequent ones, meanwhile providing historical |  |
| information. |  |
| D8. Order matters for in-context exemplars and prompts components. For very long input data, the position of the question | ⃝3 |
| (first or last) may also affect the performance. |  |
| D9. If you can not obtain the in-context exemplars from existing datasets, an alternative way is to use the zero-shot | ⃝3 |
| generated ones from the LLM itself. |  |

O1. Let the <strong>LLM check its outputs</strong> before draw the conclusion, e.g., “Check whether the above solution is correct or not.”

⃝2

O2. If the LLM can not well solve the task, you can <strong>seek help from external tools</strong> by prompting the LLM to manipulate them. In this way, the tools should be encapsulated into callable APIs with detailed description about their functions, to better guide the LLM to utilize the tools.

⃝4

O3. The prompt should be <strong>self-contained</strong>, and better not include pronouns (e.g., it and they) in the context. O4. When using LLMs for <strong>comparing</strong> two or more examples, the order affects the performance a lot. O5. Before the prompt, <strong>assigning a role for the LLM</strong> is useful to help it better fulfill the following task instruction, e.g., “I want you to act as a lawyer”. O6. OpenAI models can perform a task better in English than other languages. Thus, it is useful to first

**Other Designs**

<strong>translate the input into English</strong> and then feed it to LLMs.

O7. For multi-choice questions, it is useful to <strong>constrain the output space</strong> of the LLM. You can use a more detailed explanation or just imposing constraints on the logits. O8. For sorting based tasks (e.g., recommendation), instead of directly outputting the complete text of each item after sorting, one can <strong>assign indicators</strong> (e.g., ABCD) to the unsorted items and instruct the LLMs to directly output the sorted indicators.

⃝1 ⃝1 ⃝1 ⃝4 ⃝1 ⃝1

## Links

- Previous part: [6.1.2 Prompt Optimization (part 1)](/papers/llm-survey/6-1-2-prompt-optimization-part-1.md)
- Continues in: [6.1.2 Prompt Optimization (part 3)](/papers/llm-survey/6-1-2-prompt-optimization-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
