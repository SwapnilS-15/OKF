---
type: Paper Section
title: "9.6 Retrieval-Augmented Generation (part 2 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.6 Retrieval-Augmented Generation (part 2 of 3), pp. 89–90."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.6 Retrieval-Augmented Generation"]
pages: [89, 90]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=89"
    title: "A Survey of Large Language Models, pp. 89–90"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.6 Retrieval-Augmented Generation (part 2 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.6 Retrieval-Augmented Generation · pp. 89–90*

[p. 89]

• Retrieval method improvement. The incorporation of retrieval supplements the LLM with relevant contextual information, and the retrieval performance directly affects the quality of the final generated response [454]. To design effective retrieval strategy, an important factor to consider is the text granularity. Intuitively, a coarser granularity (e.g., document-level) may result in efficient retrieval but tend to incorporate substantial irrelevant information, while a finer granularity (e.g., sentence-level) increases the proportion of relevant content in the retrieval results but can lead to higher retrieval latency. To balance relevance and latency, existing research work proposes using “propositions” as the retrieval unit [1031], corresponding to semantically complete and relatively independent text fragments, which can effectively reduce the recall of irrelevant information. In particular, they mainly use GPT-4 to synthesize instruction data for the extraction of proposition text, training a smaller model specifically to construct proposition text data [1031]. Furthermore, to improve retrieval performance, methods such as query expansion and query rewriting can be utilized to optimize query formulation. Query expansion focuses on adding supplementary information to the original query, such as incorporating related entity information or providing detailed explanations of key information in the query [796], which helps strengthen relevance matching. However, traditional query expansion methods may disrupt the original semantics for complex queries. To address this issue, we can employ LLMs to decompose complex queries into several sub-queries, which are subsequently expanded individually, allowing for multi-path recall of related information [1032]. As another query enhancment technique, query rewriting focuses on modifying the query content to highlight key information and eliminate potential ambiguities, facilitating the retrieval of related documents [1033]. LLMs can be applied directly to query rewriting, transforming the original query into a more suitable form through well-designed prompts [1034]. To reduce inference overhead, the query optimization capabilities of LLMs can also be transferred to smaller models through knowledge distillation [1035].

• Retrieval results refinement. In addition to the initial retrieval methods, the refinement of retrieval results also plays an important role in RAG systems, since the retrieved documents may be not best suited for RAG systems, e.g., LLMs might have difficulty in utilizing long contexts or be affected by irrelevant information in the retrieved documents. As a solution, the documents returned during the retrieval stage can be reranked according to their relevance to the input [1036], filtering out low-quality or irrelevant documents or placing less relevant documents in non-optimal positions within the prompt. Furthermore, both generation and reranking tasks [1027] can be jointly optimized to faciliate better utilize of context documents. Additionally, LLMs

[p. 90]

can be directly used for document re-ranking by designing specific prompts or using context examples to accomplish this task [777]. In addition to document filtering or reranking, information extraction or automatic summarization techniques can be employed to refine the retrieved content by extracting more concise and query-relevant content from the retrieved documents. Furthermore, existing research has proposed token-level compression strategies [1037], which select important tokens and remove unimportant parts from the candidate documents.

## Links

- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Previous part: [9.6 Retrieval-Augmented Generation (part 1)](/papers/llm-survey/9-6-retrieval-augmented-generation-part-1.md)
- Continues in: [9.6 Retrieval-Augmented Generation (part 3)](/papers/llm-survey/9-6-retrieval-augmented-generation-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
