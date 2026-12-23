---
type: Paper Section
title: "2.2 Technical Evolution of GPT-series Models (part 4 of 6)"
description: "LLM Survey, 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models (part 4 of 6), pp. 9–10."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["2 OVERVIEW", "2.2 Technical Evolution of GPT-series Models"]
pages: [9, 10]
part: [4, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=9"
    title: "A Survey of Large Language Models, pp. 9–10"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2 Technical Evolution of GPT-series Models (part 4 of 6)

*A Survey of Large Language Models › 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models · pp. 9–10*

[p. 9]

ChatGPT
+code
GPT-1
GPT-2
GPT-3.5
GPT-3
Codex
GPT-4
strong reasoning ability
decoder-only architecture
unsupervised multitask learner
in-context learning
code pre-training
generative pre-training
scaling the model size
exploring scaling limits
GPT-4 Turbo
longer context window
+instruction        +RLHF        +chat
code-davinci-002
gpt-3.5-turbo
text-davinci-002
text-davinci-003
GPT-4 Turbo with vision
capable code model
human alignment
instruction following
excellent comprehensive ability
multimodal ability

Fig. 4: A brief illustration for the technical evolution of GPT-series models. We plot this figure mainly based on the papers, blog articles and official APIs from OpenAI. Here, solid lines denote that there exists an explicit evidence (e.g., the official statement that a new model is developed based on a base model) on the evolution path between two models, while dashed lines denote a relatively weaker evolution relation.

demonstrates a key capacity leap by scaling of the (nearly same) generative pre-training architecture.

• GPT-3. GPT-3 [55] was released in 2020, which scaled the model parameters to an ever larger size of 175B. In the GPT-3’s paper, it formally introduced the concept of in-context learning (ICL), which utilizes LLMs in a fewshot or zero-shot way. ICL can teach (or instruct) LLMs to understand the tasks in the form of natural language text. With ICL, the pre-training and utilization of LLMs converge to the same language modeling paradigm: pre-training pre-dicts the following text sequence conditioned on the context, while ICL predicts the correct task solution, which can be also formatted as a text sequence, given the task description and demonstrations. GPT-3 not only demonstrates very excellent performance in a variety of NLP tasks, but also on a number of specially designed tasks that require the abilities of reasoning or domain adaptation. Although the GPT-3’s paper does not explicitly discuss the emergent abilities of LLMs, we can observe large performance leap that might transcend the basic scaling law [30], e.g., larger models have significantly stronger ICL ability (illustrated in the original

though it wasn’t called ICL at that time.

Figure 1.2 of the GPT-3’s paper [55]). Overall, GPT-3 can be viewed as a remarkable landmark in the journey evolving from PLMs to LLMs. It has empirically proved that scaling the neural networks to a significant size can lead to a huge increase in model capacity.

**Capacity Enhancement**. Due to the strong capacities, GPT-3 has been the base model to develop even more capable LLMs for OpenAI. Overall, OpenAI has explored two major approaches to further improving the GPT-3 model, i.e., training on code data and alignment with human preference, which are detailed as follows.

• Training on code data. A major limitation of the original GPT-3 model (pre-trained on plain text) lies in the lack of the reasoning ability on complex tasks, e.g., completing the code and solving math problems. To enhance this ability, Codex [105] was introduced by OpenAI in July 2021, which was a GPT model fine-tuned on a large corpus of GitHub code. It demonstrated that Codex can solve very difficult programming problems, and also lead to a significant performance improvement in solving math problems [126]. Further, a contrastive approach [127] to training text and code embedding was reported in January 2022, which was

17. GPT-2 essentially used ICL for unsupervised task learning,

[p. 10]

shown to improve a series of related tasks (i.e., linearprobe classification, text search and code search). Actually, the GPT-3.5 models are developed based on a code-based GPT model (i.e., code-davinci-002), which indicates that training on code data is a very useful practice to improve the model capacity of GPT models, especially the reasoning ability. Furthermore, there is also a speculation that training on code data can greatly increase the chain-of-thought prompting abilities of LLMs [47], while it is still worth further investigation with more thorough verification.

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Topic: [Codex](/topics/codex.md)
- Topic: [GPT-3](/topics/gpt-3.md)
- Topic: [InstructGPT](/topics/instructgpt.md)
- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Previous part: [2.2 Technical Evolution of GPT-series Models (part 3)](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md)
- Continues in: [2.2 Technical Evolution of GPT-series Models (part 5)](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-5.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
