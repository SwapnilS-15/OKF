---
type: Method
title: Retrieval-augmented generation (RAG)
description: Retrieving relevant documents from an external source (web, knowledge base) and adding them to the LLM's prompt so the answer is grounded in up-to-date or domain-specific information.
tags: [method, retrieval, llm, hallucination-mitigation]
aliases: [RAG, retrieval augmentation, retrieval-augmented LLM, grounding, retriever, reranking]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/9-6-retrieval-augmented-generation-part-1.md"
    title: "A Survey of Large Language Models: 9.6 Retrieval-Augmented Generation (part 1 of 3) (pp. 88–89)"
  - id: s2
    resource: "/papers/llm-survey/9-6-retrieval-augmented-generation-part-2.md"
    title: "A Survey of Large Language Models: 9.6 Retrieval-Augmented Generation (part 2 of 3) (pp. 89–90)"
  - id: s3
    resource: "/papers/llm-survey/9-7-4-hallucination-mitigation.md"
    title: "A Survey of Large Language Models: 9.7.4 Hallucination Mitigation (p. 92)"
  - id: s4
    resource: "/papers/llm-survey/8-1-2-llm-for-information-retrieval-part-1.md"
    title: "A Survey of Large Language Models: 8.1.2 LLM for Information Retrieval (part 1 of 2) (pp. 71–72)"
  - id: s5
    resource: "/papers/llm-survey/8-1-5-kg-enhanced-llm-part-1.md"
    title: "A Survey of Large Language Models: 8.1.5 KG-Enhanced LLM (part 1 of 2) (pp. 75–76)"
  - id: s6
    resource: "/papers/foundation-models/4-1-4-memory.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.1.4 Memory. (pp. 78–79)"
  - id: s7
    resource: "/papers/helm/1-2-empirical-findings-part-2.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 2 of 4) (pp. 7–8)"
  - id: s8
    resource: "/papers/helm/3-4-information-retrieval.md"
    title: "Holistic Evaluation of Language Models: 3.4 Information retrieval (pp. 20–21)"
  - id: s9
    resource: "/papers/sparks-of-agi/5-1-tool-use.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 5.1 Tool use (pp. 43–44)"
---

# Retrieval-augmented generation (RAG)

## Summary

LLMs struggle with real-time information and specialized domain knowledge when they rely only on what is in their parameters. RAG retrieves relevant information "from external sources (e.g., the internet or domain-specific knowledge bases) using an information retrieval system" and puts it into the prompt "to reduce the factual errors in generated content". It can also be seen as a prompting strategy ([9.6 Retrieval-Augmented Generation](/papers/llm-survey/9-6-retrieval-augmented-generation-part-1.md), p. 88). This bundle and the notebook that queries it are themselves a small RAG system: retrieve concepts, then generate the answer.

## What the papers say

### A Survey of Large Language Models
- **Basic workflow** ([9.6, part 1](/papers/llm-survey/9-6-retrieval-augmented-generation-part-1.md), p. 88):
  1. **Context retrieval:** build a search index, then retrieve with *lexical* methods (sparse vectors, an inverted index and lexical matching) or *semantic* methods (dense vectors).
  2. **Prompt construction:** put the retrieved documents and task description into the prompt, e.g. "Please refer to the information contained in the following documents…". Long contexts suffer from biased attention ("lost in the middle"), so retrieved text is often reordered or compressed.
  3. **Response generation:** the LLM answers from the context. Retrieved text can be irrelevant or contradictory, so the model can self-check, re-retrieve, or judge whether retrieval is needed at all.
- **Improvements** ([9.6, part 2](/papers/llm-survey/9-6-retrieval-augmented-generation-part-2.md), p. 89):
  - *Retrieval granularity:* document-level is efficient but noisy, sentence-level is more relevant but slower.
  - *Result refinement:* reranking, filtering, extraction, summarization and token-level compression of retrieved documents. LLMs can act as rerankers themselves.
- **Against hallucination:** RAG is one of the main mitigation methods, with variants like retrieving after generation to edit the answer (Verify-and-Edit) or interleaving retrieval with chain-of-thought (IRCoT) ([9.7.4 Hallucination Mitigation](/papers/llm-survey/9-7-4-hallucination-mitigation.md), p. 92). See [hallucination](/topics/hallucination.md).
- LLMs are also used *for* retrieval ([8.1.2 LLM for Information Retrieval](/papers/llm-survey/8-1-2-llm-for-information-retrieval-part-1.md), p. 71). Knowledge-graph-enhanced LLMs are a related direction ([8.1.5](/papers/llm-survey/8-1-5-kg-enhanced-llm-part-1.md), p. 75).

### Foundation Models report
- Retrieval mechanisms trade off against learned representations. Strong memorization through retrieval vs. richer abstract representations learned under an information bottleneck: "over-reliance on retrieval reduces the opportunities to learn how to represent information in compact and abstract manners" ([4.1.4 Memory](/papers/foundation-models/4-1-4-memory.md), p. 79).

### HELM
- Information retrieval (MS MARCO passage ranking) is a core scenario. The best LMs beat classical retrieval and sometimes match fine-tuned neural retrievers, but trail the state of the art ([1.2 Empirical findings, part 2](/papers/helm/1-2-empirical-findings-part-2.md), p. 7; [3.4 Information retrieval](/papers/helm/3-4-information-retrieval.md), p. 20).

### Sparks of AGI
- GPT-4 can use a search engine as a tool to fill gaps in its world knowledge ([5.1 Tool use](/papers/sparks-of-agi/5-1-tool-use.md), p. 43). See [tool use](/topics/tool-use.md).

## Related topics
- [Hallucination](/topics/hallucination.md)
- [Tool use](/topics/tool-use.md)
- [In-context learning](/topics/in-context-learning.md)
