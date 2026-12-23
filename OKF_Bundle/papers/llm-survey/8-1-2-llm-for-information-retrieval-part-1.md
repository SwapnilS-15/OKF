---
type: Paper Section
title: "8.1.2 LLM for Information Retrieval (part 1 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.2 LLM for Information Retrieval (part 1 of 2), pp. 71–72."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.2 LLM for Information Retrieval"]
pages: [71, 72]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=71"
    title: "A Survey of Large Language Models, pp. 71–72"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.2 LLM for Information Retrieval (part 1 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.2 LLM for Information Retrieval · pp. 71–72*

[p. 71]

The goal of information retrieval (IR) systems is to assist users in discovering ideal information resources (typically documents) and mitigating the information overload issue. Typically, contemporary IR systems adopt a retrieve-thenrerank pipeline framework [54]. Within this framework, the retriever initially retrieves relevant information from a large-scale corpus, and the reranker subsequently performs multi-stage ranking procedure to acquire the most relevant information [776]. Since the advent of LLMs has significant impact on the way of information access, we discuss how it advances the development of IR from two main aspects, namely LLMs as IR models and LLM-enhanced IR models.

**LLMs as IR Models.** Existing IR models can be overall categorized into sparse models (relying on term-based lexical similarity) and dense models (relying on embedding based semantic similarity) [54]. Specially, dense models are mainly implemented by fine-tuned PLMs (e.g., BERT). Compared to PLMs, LLMs have more strong model capacities in capturing text semantics, thus having the potential to improve existing dense IR models. However, due to the high overhead of LLMs, the majority of studies concentrate on employing LLMs as rerankers, aiming to refine the ranking of retrieved candidates. To achieve this, recent efforts often formulate special instructions that enable LLMs to perform reranking on a small set of provided candidate documents. Typically, such an approach does not necessitate model training, and achieve promising results compared with well-trained reranking methods [777, 778]. Specially, the LLM-based reranking approach can be implemented in different ways by zero-shot or few-shot instruction, including pointwise (estimating the relevance scores for querydocument pairs) [779], pairwise (determining the relevance order of two documents) [778], or listwise ranking (sorting a subset of candidate documents) [780]. The essence of these methods lies

[p. 72]

in the special design of instructions for text reranking, such as sliding window strategy for document lists [777, 781], setwise selection prompting [782], fine-grained relevance labels incorporation [783], and pairwise comparison prompting [778]. In addition, recent efforts employ LLMs to generate intermediate texts (e.g., URLs) as retrieval results using few-shot demonstrations [784]. To further enhance the model performance, LLMs can be specially fine-tuned as backbones for reranking [785, 786] or retrieval (including dense retrieval [54] and model-based retrieval [787, 788]), similar to the fine-tuning process for traditional PLM-based IR models [785]. However, fine-tuning LLMs as IR models entails considerable expenses given the huge parameter scale of LLMs.

**LLM-Enhanced IR Models.** As another major research direction, LLMs can be employed to improve existing IR models (e.g., small models). A common challenge faced by existing IR models is the lack of relevant judgment annotation [789, 790]. To tackle this problem, LLMs can be instructed to annotate positive or negative documents for a given query [791], or to generate corresponding queries based on a set of documents in the corpus by referring to a few demonstrations [792, 793]. In addition to training data augmentation, LLM has the potential to improve existing IR models by refining the search-oriented informativeness of both queries and documents. In IR systems, the input queries may be constrained by a user’s cognitive and cultural competency, making it challenging to accurately express the real intent, and irrelevant content present in documents can also impact the relevance evaluation with the query. As a solution, LLM can be utilized to rewrite the query for enhancing the understanding of the query intent and incorporating additional knowledge into the query through well-designed instructions. The rewritten query can take the form of an improved version of the original query [794], a document in the corpus that related to the query [795], or an expansion of the query that concatenated with a pseudo generated document [796]. In addition, documents can also be expanded with queries that are generated based on the original documents using LLMs for context extension [797].

## Links

- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Continues in: [8.1.2 LLM for Information Retrieval (part 2)](/papers/llm-survey/8-1-2-llm-for-information-retrieval-part-2.md)
- Parent section: [8.1 LLM for Research Community](/papers/llm-survey/8-1-llm-for-research-community.md)
- Previous section: [8.1.1 LLM for Classic NLP Tasks](/papers/llm-survey/8-1-1-llm-for-classic-nlp-tasks-part-2.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
