---
type: Paper Section
title: "10 CONCLUSION AND FUTURE DIRECTIONS (part 1 of 5)"
description: "LLM Survey, 10 CONCLUSION AND FUTURE DIRECTIONS (part 1 of 5), pp. 96–97."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["10 CONCLUSION AND FUTURE DIRECTIONS"]
pages: [96, 97]
part: [1, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=96"
    title: "A Survey of Large Language Models, pp. 96–97"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10 CONCLUSION AND FUTURE DIRECTIONS (part 1 of 5)

*A Survey of Large Language Models › 10 CONCLUSION AND FUTURE DIRECTIONS · pp. 96–97*

[p. 96]

In this survey, we have reviewed the recent progress of large language models (LLMs), and introduced the key concepts, findings, and techniques for understanding and utilizing LLMs. We focus on the large-sized models (i.e., having a size larger than 10B) while excluding the contents of early pre-trained language models (e.g., BERT and GPT-2) that have

been well covered in the existing literature. In particular, our survey has discussed four important aspects of LLMs, i.e., pre-training, adaptation, utilization, and evaluation. For each aspect, we highlight the techniques or findings that are key to the success of LLMs. Furthermore, we also summarize the available resources for developing LLMs and discuss important implementation guidelines for reproducing LLMs. This survey tries to cover the most recent literature about LLMs and provides a good reference resource on this topic for both researchers and engineers.

Next, we summarize the discussions of this survey, and introduce the challenges and future directions for LLMs, in the following aspects.

**Basics and Principles.** Instead of training on specific task goals, LLMs learn from unsupervised pre-training on largescale text data. This is quite different from previous multi-task learning approaches, which aim to extend the training tasks as possible to achieve sufficient generalization. Thus, it is essential to reveal the basic principles or elements that establish the foundation of the abilities of LLMs. Although the basic idea of language models is intuitive, it is still challenging to formally explain why LLMs trained by simple language modeling objectives (e.g., next token prediction) can become capable of solving various real-world tasks. To investigate this problem, a promising approach is to study the capacity learning (or selection) mechanism based on unsupervised pre-training, since the model capacity of LLMs strongly depends on pre-training data. In addition, scaling plays an important role in improving the capacity of LLMs [31, 55, 64], and it is very useful to conduct more theoretical analysis about how the behaviors of large models relate to those of small models, e.g., what behaviors of large models can be inferred from small models and what can’t be predicted indeed. Another research direction is to explore more deep analysis on model generalization for LLMs, since increasing concerns have been raised about whether LLMs can generalize beyond the knowledge encoded by pre-training data. Furthermore, data contamination has become a severe issue for fairly assessing the performance of LLMs [740], and thus setting appropriate evaluation protocol will be the basis to investigate and analyze the model capacity of LLMs.

**Model Architecture.** Due to the scalability and effectiveness, Transformer has become the de facto architecture for building LLMs. Various strategies have been proposed to improve the performance of this architecture, such as neural network configuration and scalable parallel training (see discussions in Section 4.2.2). However, Transformer still suffers from high training costs and slow inference rates. More efforts [270, 271] are still in need to develop improved model architectures for large-scale pre-training. Specially, system-level or hardware-level optimization (e.g., FlashAttention [303]) is worth more exploration to improve the efficiency of Transformer architectures. In addition, as an important basic capacity, existing LLMs typically maintain a long context window. For example, the most recent GPT-4 Turbo enables a long context of 128K tokens, and Claude 2.1 also supports the input up to 200K tokens. Although many efforts have been made to enhance the long context

[p. 97]

modeling ability of LLMs [283, 943], the resulting models still can’t well process the information in the context window [949]. To address this issue, specific architecture adaptations or algorithms might be needed to enhance the modeling and utilization of long context information. Another worrying concern is that existing work mostly focuses on training LLMs with decoder-only Transformers. Despite the effectiveness, it severely limits the more wide, diverse explorations on alternative model architectures.

## Links

- Continues in: [10 CONCLUSION AND FUTURE DIRECTIONS (part 2)](/papers/llm-survey/10-conclusion-and-future-directions-part-2.md)
- Previous section: [9.8.4 Extended Discussion](/papers/llm-survey/9-8-4-extended-discussion.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
