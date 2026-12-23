---
type: Paper Section
title: "7.1.2 Knowledge Utilization (part 1 of 3)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.2 Knowledge Utilization (part 1 of 3), pp. 58–59."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.1 Basic Ability", "7.1.2 Knowledge Utilization"]
pages: [58, 59]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=58"
    title: "A Survey of Large Language Models, pp. 58–59"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.1.2 Knowledge Utilization (part 1 of 3)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.2 Knowledge Utilization · pp. 58–59*

[p. 58]

Knowledge utilization is an important ability of intelligent systems to accomplish knowledge-intensive tasks (e.g., commonsense question answering and fact completion) based on supporting factual evidence. Concretely, it requires LLMs to properly utilize the rich factual knowledge from the pre-training corpus or retrieve external data when necessary. In particular, question answering (QA) and knowledge completion have been two commonly used tasks for evaluating this ability. According to the test tasks (question answering

or knowledge completion) and evaluation settings (with or without external resources), we categorize existing knowledge utilization tasks into three types, namely closed-book QA, open-book QA, and knowledge completion.

**Closed-Book QA.** Closed-book QA tasks [654] test the acquired factual knowledge of LLMs from the pre-training corpus, where LLMs should answer the question only based on the given context without using external resources. For evaluating this ability, there are several datasets that can be leveraged, including Natural Questions [556], Web Questions [559], and TriviaQA [560], where the accuracy metric is widely adopted. Empirical results have revealed that LLMs can perform well in this setting and even match the performance of state-of-the-art open-domain QA systems [56]. Also, the performance of LLMs on closed-book QA tasks shows a scaling law pattern in terms of both model size and data size: scaling the parameters and training tokens can increase the capacity of LLMs and help them learn (or memorize) more knowledge from the pre-training data [56]. Further, under a similar parameter scale, LLMs with more pre-training data relevant to the evaluated tasks would achieve better performance [81]. Also, the closed-book QA setting provides a testbed for probing the accuracy of the factual knowledge encoded by LLMs. However, as shown in existing work [55], LLMs might perform less well on QA tasks relying on fine-grained knowledge, even when it exists in the pre-training data.

**Open-Book QA.** Unlike closed-book QA, in open-book QA tasks, LLMs can extract useful evidence from the external knowledge base or document collections, and then answer the question based on the extracted evidence [655–658]. Typical open-book QA datasets (e.g., Natural Questions [556], OpenBookQA [568], and SQuAD [571]) have overlap with closed-book QA datasets, but they incorporate external data sources, e.g., Wikipedia. The metrics of accuracy and F1 score are widely used in open-book QA tasks for evaluation. To select relevant knowledge from external resources, LLMs are often paired with a text retriever (or even a search engine), which is trained independently or jointly with LLMs [81, 655, 659]. Also, previous work [660–662] has indicated that retrievers can assist LLMs in verifying and rectifying the reasoning path. In evaluation, existing studies mainly focus on testing how LLMs utilize the extracted knowledge to answer the question and show that the retrieved evidence can largely improve the accuracy of the generated answers, even enabling a smaller LLM to outperform 10× larger ones [655, 659]. Further, open-book QA tasks can be also employed to evaluate the recency of knowledge information. Pre-training or retrieving from outdated knowledge resources may cause LLMs to generate incorrect answers for time-sensitive questions [655].

**Knowledge Completion.** In knowledge completion tasks, LLMs might be (to some extent) considered as a knowledge

to extract and utilize useful information from external knowledge resources, as the antithesis of closed-book QA (only using the encoded information from pre-training corpus). Note that there is a dataset also named OpenBookQA [568], which follows the settings of open-book QA tasks by extracting and utilizing external science facts.

38. In this part, open-book QA refers to the QA tasks that require

[p. 59]

Bob’s wife is Amy. Bob’s daughter is Cindy.
Explain RLHF for LLMs.
Who is Cindy to Amy?
RLHF stands for "Rights, Limitations, Harms, and
Freedoms" and is a framework for …… models like
Cindy is Amy’s daughter-in-law.
LLMs (Large Language Models).
(a) Intrinsic hallucination        (b) Extrinsic hallucination

Fig. 17: Examples of intrinsic and extrinsic hallucination for a public LLM (access date: March 19, 2023). As an example of intrinsic hallucination, the LLM gives a conflicting judgment about the relationship between Cindy and Amy, which contradicts the input. For extrinsic hallucination, in this example, the LLM seems to have an incorrect understanding of the meaning of RLHF (reinforcement learning from human feedback), though it can correctly understand the meaning of LLMs (in this context).

## Links

- Continues in: [7.1.2 Knowledge Utilization (part 2)](/papers/llm-survey/7-1-2-knowledge-utilization-part-2.md)
- Parent section: [7.1 Basic Ability](/papers/llm-survey/7-1-basic-ability.md)
- Previous section: [7.1.1 Language Generation](/papers/llm-survey/7-1-1-language-generation-part-4.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
