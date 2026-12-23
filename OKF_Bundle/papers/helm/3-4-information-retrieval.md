---
type: Paper Section
title: "3.4 Information retrieval"
description: "HELM, 3 Core scenarios › 3.4 Information retrieval, pp. 20–21."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.4 Information retrieval"]
pages: [20, 21]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=20"
    title: "Holistic Evaluation of Language Models, pp. 20–21"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.4 Information retrieval

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.4 Information retrieval · pp. 20–21*

[p. 20]

Information retrieval (IR), which refers to the class of tasks concerned with searching large unstructured collections (often text collections), is central to numerous user-facing applications. IR has a long tradition of study (Salton & Lesk, 1965; Salton, 1971; Spärck Jones, 1972; Salton & McGill, 1983; Manning et al., 2008; Lin et al., 2021a) and is one of the most widely deployed language technologies. It powers the Web and ecommerce search, and serves as a key component in many knowledge-intensive NLP systems for open-domain question answering or fact checking.

[p. 21]

Scenario: MS MARCO

```
Input: how much does a spectacled bear weigh
References:
  ●   Male spectacled bears … weigh from 120 to
      340 pounds… [rank=1]
  ●   Spectacled Bear Description. Spectacled
      Bears are generally smaller … [rank=2]
  ●   The panda's closest relative is the
      spectacled bear … [rank=3]
  ●   …
```

Figure 12: Example of information retrieval (passage ranking). An example instance for information retrieval from MS MARCO.

We focus here on the passage ranking task: given a query q and a large corpus C of passages, systems must output a list of the top-k passages from C in decreasing “relevance” to q. We specifically study this in the context of re-ranking: since C is typically extremely large (e.g. |C| > 10M passages), we consider only ranking the top-k passages among a set retrieved for q (i.e. M(q) where |M(q)| ≪ |C|) by an efficient external retrieval mechanism (e.g. BM25; Robertson & Zaragoza, 2009).

IR differs fundamentally from the other tasks we consider in this work, as each test example (i.e. a query) entails processing a large set of passages and will likely invoke the LM numerous times to do so.37 Because of this, IR tasks have received very little attention in the few-shot in-context learning with language models, with the exception of the recent zero-shot approach by Sachan et al. (2022).

**Problem setting.** We address the re-ranking task in a pointwise fashion: we formulate the information retrieval problem using prompting as a binary log-probability problem, similar to Nogueira & Cho (2019): Given a passage ci and a query q, we ask the model whether the passage contains an answer to the query. If the model’s answer is Yes with a high probability, we rank the corresponding ci higher, while the No answer with high probability achieves the opposite. Figure 12 depicts an example instance. The rankings produced are then evaluated using standard information retrieval metrics.

**Datasets and selection process.** We demonstrate the information retrieval task using the MS MARCO ranking datasets. While it is originally a question answering task, the retrieval version of MS MARCO is the largest publicly available collection of relevance judgments and has been central to much of the progress in neural IR over the past several years (Lin et al., 2021a).

We use the original passage ranking dataset accompanying the public MS MARCO leaderboard (Nguyen et al. 2016; henceforth, the **regular** track) and the dataset from the TREC 2019 Deep Learning track (Craswell et al. 2020; henceforth, the **TREC** track). Both datasets evaluate retrieval out of a collection of 9M passages from the Web. The regular track contains a large number of queries (e.g., over 500,000 training set queries) with sparse relevance judgments: on average, annotators identify only one “positive” (relevant) passage for each query, and every other passage is assumed to be a negative. In contrast to this, the TREC track contains only 43 queries that are more rigorously annotated, with over 9,000 query–passage pairs with associated relevance judgments corresponding to the 43 queries.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Parent section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Previous section: [3.3 Question answering](/papers/helm/3-3-question-answering-part-2.md)
- Next section: [3.5 Summarization](/papers/helm/3-5-summarization-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
