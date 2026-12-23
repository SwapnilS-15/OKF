---
type: Paper Section
title: "6.2.2 Demonstration Design (part 1 of 2)"
description: "LLM Survey, 6 UTILIZATION › 6.2 In-Context Learning › 6.2.2 Demonstration Design (part 1 of 2), p. 50."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.2 In-Context Learning", "6.2.2 Demonstration Design"]
pages: [50, 50]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=50"
    title: "A Survey of Large Language Models, p. 50"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2.2 Demonstration Design (part 1 of 2)

*A Survey of Large Language Models › 6 UTILIZATION › 6.2 In-Context Learning › 6.2.2 Demonstration Design · p. 50*

[p. 50]

Several studies have shown that the effectiveness of ICL is highly affected by the design of demonstrations [425, 480, 481] Following the discussion in Section 6.2.1, we will introduce the demonstration design of ICL from three major aspects, i.e., demonstration selection, format, and order.

**Demonstration Selection.** The performance of ICL tends to have a large variance with different demonstration examples [420], so it is important to select a subset of examples that can effectively leverage the ICL capability of LLMs. There are two main demonstration selection approaches, namely heuristic and LLM-based approaches:

• Heuristic approaches. Due to their simplicity and low costs, existing work widely adopts heuristic methods to select demonstrations. Several studies employ a k-NN based retriever to select examples that are semantically relevant to the query [420, 482]. However, they perform the selection individually for each example, rather than evaluating the example set as a whole. To resolve this issue, diversitybased selection strategies are proposed to choose the most representative set of examples for specific tasks [483, 484]. Furthermore, in [485], both relevance and diversity are taken into consideration when selecting demonstrations.

• LLM-based approaches. Another line of work selects demonstrations by making use of LLMs. For example, LLMs

originally defined to be a combination of the task description and demonstration examples, wherein either component is dispensable. Following this definition, when a LLM is required to solve an unseen task by using only task descriptions, it can be also considered to perform ICL for task solving, whereas the ICL ability can be enhanced by instruction tuning.

can be utilized to directly measure the informativeness of each example according to the performance gain after adding the example [486]. In addition, EPR [421] proposes a two-stage retrieval approach that first recalls similar examples with an unsupervised method (e.g., BM25) and then ranks them using a dense retriever (trained with positive and negative examples labeled by LLMs). As an alternative approach, the task of demonstration selection can be formulated into a RL problem, where LLMs serve as the reward function to provide feedback for training the policy model [487]. Since LLMs perform well for text annotation [488], some recent studies employ LLM itself as the demonstration generator without human intervention [489].

To summarize, as discussed in [490], the selected demonstration examples in ICL should contain sufficient information about the task to solve as well as be relevant to the test query, for the above two selection approaches.

**Demonstration Format.** After selecting task examples, the next step is to integrate and format them into a natural language prompt for LLMs. A straightforward method is to instantiate a pre-defined template with the corresponding input-output pairs [36]. To construct more informative templates, recent studies consider adding task descriptions [69] or enhancing the reasoning capability of LLMs with chainof-thought prompts [33]. For instance, in [179], the authors collect a large-scale dataset with task descriptions written by humans. After tuning with this dataset, the performance on seen tasks can be boosted, and LLMs can also generalize to unseen tasks to some extent. To reduce the annotation costs, a semi-automated approach has been proposed in [147] by employing a seed set consisting of human-written task descriptions to guide LLMs to generate task descriptions for new tasks. Since it is costly to manually annotate demonstration formats for different tasks, some work also studies how to automatically generate high-quality ones. As two representative methods, Auto-CoT [427] leverages LLMs with the zero-shot prompt “Let’s think step by step” for generating intermediate reasoning steps, while least-to-most prompting [432] first queries LLMs to perform problem decomposition and then utilizes LLMs to sequentially solve sub-problems based on the intermediate answers to previously solved ones.

## Links

- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Continues in: [6.2.2 Demonstration Design (part 2)](/papers/llm-survey/6-2-2-demonstration-design-part-2.md)
- Parent section: [6.2 In-Context Learning](/papers/llm-survey/6-2-in-context-learning.md)
- Previous section: [6.2.1 ICL Formulation](/papers/llm-survey/6-2-1-icl-formulation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
