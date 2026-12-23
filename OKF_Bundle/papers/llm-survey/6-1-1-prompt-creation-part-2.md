---
type: Paper Section
title: "6.1.1 Prompt Creation (part 2 of 3)"
description: "LLM Survey, 6 UTILIZATION › 6.1 Prompting › 6.1.1 Prompt Creation (part 2 of 3), pp. 45–46."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.1 Prompting", "6.1.1 Prompt Creation"]
pages: [45, 46]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=45"
    title: "A Survey of Large Language Models, pp. 45–46"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.1 Prompt Creation (part 2 of 3)

*A Survey of Large Language Models › 6 UTILIZATION › 6.1 Prompting › 6.1.1 Prompt Creation · pp. 45–46*

[p. 45]

• Contextual information. In addition to the task description and input data, contextual or background information is also essential for specific tasks. For example, retrieved documents are highly useful for open-domain question answering as supporting evidence. Both the quality of the retrieved documents and their relevance to the question have an impact on the generated answers [454]. Thus, it needs to include such information in a proper prompt pattern or expression format. Furthermore, in-context task exemplars are also helpful for eliciting LLMs to accomplish a complex task, which can better depict the task goal, the special output formats, and the mapping relation between input and output.

• Prompt style. For different LLMs, it is important to design a suitable prompt style for eliciting their abilities to solve specific tasks. Overall, one should express the prompt as a clear question or detailed instruction that can be well understood and answered. In some cases, it is also useful to add the prefix or suffix to better guide LLMs. For example, using the prefix “Let us think step by step” can help elicit LLMs perform step-by-step reasoning, and using the prefix “You are an expert on this task (or in this domain)” can boost the performance of LLMs in some specific tasks. Further, for chat-based LLMs (e.g., ChatGPT), instead of directly feeding a long or complex task prompt, it is suggested to decompose it into multiple prompts for the sub-tasks and then feed them into LLMs via a multi-turn conversation [441].

**Design Principles.** Based on the key ingredients of prompts, we summarize several critical design principles that can help create more effective prompts for solving various tasks.

• Expressing the task goal clearly. Task descriptions should not be ambiguous or unclear, which likely lead to inaccurate or inappropriate responses. This highlights the

need for clear and unambiguous directives when utilizing these models [66]. A clear and detailed description should contain various elements to explain a task, including task objective, input/output data (e.g., “Given a long document, I want you to generate a concise summary.”), and the response constraints (e.g., “the length of the summary cannot exceed 50.”). By providing a well-clarified task description, LLMs can more effectively understand the target task and generate the desired output.

• Decomposing into easy, detailed sub-tasks. To solve complex tasks, it is important to decompose the difficult task into several more easier, detailed sub-tasks for helping LLMs accomplish the goal step by step, which is closely related to the planning technique in Section 6.4. For example, following the suggestion [447], we can explicitly list the subtasks in the form of multiple numbered items (e.g., “Braid a coherent narrative by performing the following tasks: 1. ...; 2. ...; 3....”). By decomposing a target task into sub-tasks, LLMs can focus on solving easier sub-tasks and finally achieve more accurate results for complex tasks.

• Providing few-shot demonstrations. As discussed in Section 6.2, LLMs can benefit from in-context learning for solving complex tasks, where the prompts contain a small number of task examples of the desired input-output pairs, i.e., few-shot demonstrations. Few-shot demonstrations can help LLMs learn the semantic mapping between input and output without parameter tuning. In practice, it is suggested that one should generate a few high-quality demonstrations for the target task, which would highly benefit the final task performance.

• Utilizing model-friendly format. Since LLMs are pre-trained on specially constructed datasets, there are some prompt formats that can make LLMs better understand the instruction. For example, as the OpenAI documentation suggests, we can use ### or """ as a stop symbol to separate the instruction and context, which can be better

[p. 46]

understood by LLMs. As a general guideline, most existing LLMs perform a task better in English, thus it is useful to employ English instructions to solve difficult tasks based on machine translation.

• Adopting role-playing strategies. Since LLMs are pre-trained on extensive corpora containing diverse characters and dialogues, they possess an inherent ability for roleplaying. This feature can be harnessed through specific prompts to enhance the corresponding capacity for some specific domains [455]. For instance, when solving a math problem, we can use a prompt prefix like “You are an expert in mathematics”. This enables LLMs to solve the problem from an expert’s perspective, thereby leveraging their pretrained knowledge more effectively. By guiding LLMs with roleplaying prompts, they can often generate more reasonable and accurate solutions.

## Links

- Previous part: [6.1.1 Prompt Creation (part 1)](/papers/llm-survey/6-1-1-prompt-creation-part-1.md)
- Continues in: [6.1.1 Prompt Creation (part 3)](/papers/llm-survey/6-1-1-prompt-creation-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
