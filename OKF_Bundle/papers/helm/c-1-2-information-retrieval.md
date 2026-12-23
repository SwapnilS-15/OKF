---
type: Paper Section
title: "C.1.2 Information Retrieval"
description: "HELM, C General metrics › C.1 Accuracy › C.1.2 Information Retrieval, pp. 130–131."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.1 Accuracy", "C.1.2 Information Retrieval"]
pages: [130, 131]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=130"
    title: "Holistic Evaluation of Language Models, pp. 130–131"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.1.2 Information Retrieval

*Holistic Evaluation of Language Models › C General metrics › C.1 Accuracy › C.1.2 Information Retrieval · pp. 130–131*

[p. 130]

**RR@K.** The correctness condition for RR@K depends on the reciprocal rank of the first relevant document, and is the default accuracy metric for **MS MARCO (regular)** for K=10.

Given rank ∈ {1, 2, 3, ...} is the position of the first relevant document:

**NDCG@K.** The correctness condition for Normalized Discounted Cumulative Gain (NDCG; Järvelin & Kekäläinen, 2002) depends on the quality the quality of a set of graded rankings (i.e. assessing more than just binary relevance), and is the default accuracy metric for **MS MARCO (TREC)** for K=10.

The Cumulative Gain CG@K measures the total value of relevant documents in a set with K documents by summing all the graded relevance values. To favor better results appearing earlier in the rankings, DCG@K

92The true test set accepts submissions at [https://huggingface.co/datasets/ought/raft-submission](https://huggingface.co/datasets/ought/raft-submission).

[p. 131]

discounts the graded\_relevance value of a document according to the rank that it appears at. That is, given that graded\_relevance(di) is the graded relevance (e.g., 0, 1, 2, or 3, where higher is more relevant) of the ith document:

NDCG@K normalizes DCG@K by dividing DCG@K by the IDCG@K, which is the DCG@K of ideal ordering of the documents (i.e., sorted according to relevance grades in descending order).

## Links

- Parent section: [C.1 Accuracy](/papers/helm/c-1-accuracy.md)
- Previous section: [C.1.1 General](/papers/helm/c-1-1-general.md)
- Next section: [C.1.3 Summarization](/papers/helm/c-1-3-summarization.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
