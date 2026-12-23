---
type: Paper Section
title: "5.1.1 Formatted Instance Construction (part 1 of 3)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.1 Formatted Instance Construction (part 1 of 3), pp. 30–31."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.1 Instruction Tuning", "5.1.1 Formatted Instance Construction"]
pages: [30, 31]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=30"
    title: "A Survey of Large Language Models, pp. 30–31"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.1 Formatted Instance Construction (part 1 of 3)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.1 Formatted Instance Construction · pp. 30–31*

[p. 30]

Generally, an instruction-formatted instance consists of a task description (called an instruction), an optional input, the corresponding output, and a small number of demonstrations (optional). As important public resources, existing studies have released a large number of labeled data formatted in natural language (see the list of available resources in Table 3) as introduced in Section 3.3.1. Next, we introduce four major methods for constructing formatted instances (see an illustration in Figure 11) and then discuss several key factors for instance construction.

**Formatting NLP Task Datasets.** Before instruction tuning was proposed, several early studies [181, 332, 333] collected the instances from a diverse range of traditional NLP tasks (e.g., text summarization, text classification, and translation) to create supervised multi-task training datasets. As a major source of instruction tuning instances, it is convenient to format these multi-task training datasets with natural language task descriptions. Specifically, recent work [28, 66, 67, 88] augments the labeled datasets with human-written task descriptions, which instructs LLMs to understand the tasks by explaining the task goal. For example, in Figure 11(a), a task description “Please answer this question” is added for each example in the question-answering task. After instruction tuning, LLMs can generalize well to other unseen tasks by following their task descriptions [28, 67, 69]. In particular, it has been shown that instructions are the crucial factor in task generalization ability for LLMs [67]: by fine-tuning the model on labeled datasets with the task descriptions removed, it results in a dramatic drop in model performance. To better generate labeled instances for instruction tuning, a crowd-sourcing platform, PromptSource [180] has been proposed to effectively create, share, and verify the task descriptions for different datasets. To enrich the training instances, several studies [28, 181, 334] also try to invert the input-output pairs of existing instances with specially designed task descriptions for instruction tuning. For instance, given a question-answer pair, we can create a new instance by predicting the answer-conditioned question (e.g., “Please

generate a question based on the answer:”).

**Formatting Daily Chat Data.** Despite that a large number of training instances have been formatted with instructions,

[p. 31]

Human-written
API collection
Seed
Instance Pool
Human-written
Instances
Task description
&
Please answer this question:
Instruction
Generation
LLM
Filter
Demonstrations
Task description
Task description
NLP Datasets
Q: What is the capital of France?
Give me a quote from a
Can you recommend some ways
A: Paris.
famous person on this topic.
to lose weight?
Q: What is the capital of Brazil?
Input-Output
A: Brasilia
Desired output written by human
Generation
LLM
Output
Input     Output
Input       Output
Here are some ways to lose weight:
Input: The importance of being honest.
Q: What is the capital of China?
1. Eat a healthy diet: Focus on …
Output: Honesty is the first chapter in
A: Beijing.
2. Increase physical activity: Engage …
the book of wisdom.
(a) Formatting Task Datasets        (b) Formatting Daily Chat Data
(c) Formatting Synthetic Data

Fig. 11: An illustration of instance formatting and three different methods for constructing the instruction-formatted instances.

they mainly come from public NLP datasets, either lacking instruction diversity or mismatching with real human needs [66]. To overcome this issue, InstructGPT [66] proposes to take the queries that real users have submitted to the OpenAI API as the task descriptions. Additionally, to enrich the task diversity, human labelers are also asked to compose the instructions for real-life tasks, including open-ended generation, open question answering, brainstorming, and chatting. Then, they let another group of labelers directly answer these instructions as the output. Finally, they pair one instruction (i.e., the collected user query) and the expected output (i.e., the human-written answer) as a training instance. Note that InstructGPT also employs these real-world tasks formatted in natural language for alignment tuning (discussed in Section 5.2). Further, GPT-4 [46] has designed potentially high-risk instructions and guided the model to reject these instructions through supervised fine-tuning for safety concerns. Considering the absence of high-quality public chat data, several studies have also collected users’ chat requests as input data, and then utilized ChatGPT or GPT-4 to generate responses as output data. A notable example of such a dataset is the conversational data from ShareGPT [153]. Additionally, Dolly [185] and OpenAssistant [186] have further released their conversation data, which has been carefully labeled by human annotators to attain a high level of quality.

## Links

- Topic: [Instruction tuning](/topics/instruction-tuning.md)
- Continues in: [5.1.1 Formatted Instance Construction (part 2)](/papers/llm-survey/5-1-1-formatted-instance-construction-part-2.md)
- Parent section: [5.1 Instruction Tuning](/papers/llm-survey/5-1-instruction-tuning.md)
- Previous section: [5.1 Instruction Tuning](/papers/llm-survey/5-1-instruction-tuning.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
