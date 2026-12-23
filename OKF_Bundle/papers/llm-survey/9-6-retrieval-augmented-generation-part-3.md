---
type: Paper Section
title: "9.6 Retrieval-Augmented Generation (part 3 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.6 Retrieval-Augmented Generation (part 3 of 3), p. 90."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.6 Retrieval-Augmented Generation"]
pages: [90, 90]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=90"
    title: "A Survey of Large Language Models, p. 90"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.6 Retrieval-Augmented Generation (part 3 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.6 Retrieval-Augmented Generation · p. 90*

[p. 90]

• Iterative retrieval enhancement. In some complex application scenarios, a single retrieval procedure may not suffice for RAG systems. To address this issue, we can further use iterative retrieval augmentation and adaptive retrieval augmentation. Iterative retrieval augmentation aims to iteratively refine the initial query based on the model’s generated results to achieve a comprehensive coverage of the required information. As it involves accumulating multiple rounds of retrieval information, the performance of RAG systems may be affected by redundant or conflicting information. To address this issue, stop mechanism has been introduced for retrieval iteration, using the LLM to evaluate the confidence of the current generation results to determine whether to continue the iteration process [662]. Additionally, for more complex scenarios, iterative retrieval can be combined with the LLM’s own CoT reasoning capability. For example, intermediate results from the chain of thought can be used as the query input for the next round of retrieval, and after completing the retrieval process, the returned results can be integrated into the chain of thought. Building on the iterative retrieval augmentation method, adaptive retrieval augmentation further enhances the LLM’s autonomous use of the retrieval mechanism [1038], thereby improving the overall framework’s efficacy in using the retrieval systems. In practical implementation, for the above two types of augmentation methods, LLM first need to determine when to use the retriever and then utilize pre-set prompts to initiate query generation and retrieval result processing [1039].

• RAG-enhanced training. In addition to the improvement strategies mentioned above, specialized training tasks can be designed to further enhance the LLM’s ability to utilize the retrieved content, including both instruction tuning and pre-training tasks. By constructing instruction data focused on retrieval context utilization [1040], instruction tuning can improve the LLM’s ability to utilize relevant retrieval information. When curating the instruction data, it is essential to consider two important issues: positional bias and irrelevant information within the input context. Specifically, relevant documents can be placed at different positions within the prompt, which can enhance the model’s attention to relevant content in various positions and prevent the model from neglecting certain positions [949]. Additionally, irrelevant information can be added to the instructions data, so as to improving the model’s ability to resist interference from such information [1041]. In addition, special training tasks can be introduced during the pre-training stage to further enhance the LLM’s retrieval and generation capabilities [657, 1042]. Existing work mainly constructs unsupervised pre-training data aimed at retrieval augmentation. A common data construction method uses portions of the original document as queries and then trains the model to

reconstruct the remaining content of the original document based on the retrieval results [1043].

## Links

- Previous part: [9.6 Retrieval-Augmented Generation (part 2)](/papers/llm-survey/9-6-retrieval-augmented-generation-part-2.md)
- Next section: [9.7 Hallucination](/papers/llm-survey/9-7-hallucination.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
