---
type: Paper Section
title: "B.2.2 MS MARCO (TREC)"
description: "HELM, B Core scenarios › B.2 Information retrieval › B.2.2 MS MARCO (TREC), pp. 126–127."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.2 Information retrieval", "B.2.2 MS MARCO (TREC)"]
pages: [126, 127]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=126"
    title: "Holistic Evaluation of Language Models, pp. 126–127"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.2.2 MS MARCO (TREC)

*Holistic Evaluation of Language Models › B Core scenarios › B.2 Information retrieval › B.2.2 MS MARCO (TREC) · pp. 126–127*

[p. 126]

**Scenario Description. MS MARCO (TREC)** (Craswell et al., 2020) is a variant of the regular MS MARCO scenario, differing only in the evaluation queries used. For the TREC track queries, passage annotations are richer where a query can have over a 100 passages annotated as opposed to 1 or 2 in the regular track. Moreover, instead of the binary annotation of the regular track (i.e., a passage is either annotated as relevant or otherwise assumed not relevant), passages in the TREC track are graded on their

90In MS MARCO (regular), the success@30 of BM25 is 54.1%. In other words, for about half of the queries, the top-30 passages obtained by BM25 do not include passages assessed as relevant, motivating our inclusion of the boosted setting in which the relevant passages are guaranteed to be scored by the re-ranking model. In principle, we can re-rank many more passages (e.g., top-1000 per query) to induce higher recall, but imposes costs that exceed the resources we have available. Alternatively, we could instead re-rank the top-30 passages of one of the recent retrieval models trained on MS MARCO, which exhibit higher recall than BM25. We opted against this choice as it conflicts with the essence of our few-shot comparison and, moreover, ties our comparisons to one of many recent retrievers. We instead use the standard classical BM25 algorithm to conduct this retrieval.

91https://microsoft.github.io/msmarco/

[p. 127]

relevance: a grade of 0 marks irrelevant passages, while higher grades (i.e., 1, 2, and 3) mark more relevant passages. To account for this difference, we use the Normalized Discounted Cumulative Gain (NDCG) metric as the main for the TREC track results. The format and the construction of the inputs are the same as the regular track.

Similar to the regular track, we compute two versions of each metric: (1) the vanilla top-k version, where the model scores the passages that appear in the top-k passages from a BM25 retriever (e.g., the metric we refer to as NDCG@10(topk = 30); (2) the boosted version, the model scores the passages in (1) and any passages that has an annotation in the relevance assessments provided (0, 1, 2, or 3) for that query even if they were not retrieved by BM25 (e.g., what we refer to as simply NDCG@10).

**Data.** The data generation steps for the TREC track are the same as the regular track. Both of the tracks use the same training dataset. We evaluate the models on the 2019 Deep Learning passage ranking track queries. This dataset has 200 queries, only 47 of which has associated judgments. The inputs for the TREC track are 488 tokens long on average, while the output is 1 token on average. We construct our prompts the same way for both of the tracks.

**Pre-processing.** The pre-processing steps for the TREC track are the same as those for the regular track.

**Data Resources.** We access the passage collection resource as in the regular track. We obtain the queries and the relevance assessments from [https://trec.nist.gov/data/deep2019.html](https://trec.nist.gov/data/deep2019.html) and [https://microsoft.github.io/msmarco/TREC-Deep-Learning-2019.html](https://microsoft.github.io/msmarco/TREC-Deep-Learning-2019.html).

## Links

- Previous section: [B.2.1 MS MARCO (regular)](/papers/helm/b-2-1-ms-marco-regular.md)
- Next section: [B.3.1 CNN/DM](/papers/helm/b-3-1-cnn-dm.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
