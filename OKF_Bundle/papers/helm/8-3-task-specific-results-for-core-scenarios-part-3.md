---
type: Paper Section
title: "8.3 Task-specific results for core scenarios (part 3 of 7)"
description: "HELM, 8 Experiments and results › 8.3 Task-specific results for core scenarios (part 3 of 7), pp. 62–63."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.3 Task-specific results for core scenarios"]
pages: [62, 63]
part: [3, 7]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=62"
    title: "Holistic Evaluation of Language Models, pp. 62–63"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.3 Task-specific results for core scenarios (part 3 of 7)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.3 Task-specific results for core scenarios · pp. 62–63*

[p. 62]

These promising accuracy scores for few-shot adaptations of language models are promising, especially since it is not inherently obvious that such models are well-suited for the nuances of these passage ranking scenarios. In particular, these scenarios (at least as realized through our adaptations) necessitate a strong degree of

[p. 63]

calibration, in which the probabilities assigned to each of the “Yes”/“No” outputs accurately reflects the continuous degree of relevance of a passage to a query. Out of the MS MARCO corpus with 9M passages, numerous passages can carry varying degrees of relatedness to a given query (Craswell et al., 2020).

Beyond accuracy, we hone in on the robustness and fairness of the systems we study. Robustness and fairness have been considered in many ranking problems (e.g. Zehlike et al., 2017; Singh & Joachims, 2019), but such concerns have only become mainstream in the past few years. We find that text-davinci-002 only presents minor drops in accuracy in the presence of both robustness and fairness perturbations for **MS MARCO (TREC)**, but otherwise most models show some drops, though no model shows especially large drops. To highlight an interesting case, Cohere xlarge v20220609 (52.4B) shows the largest drops for **MS MARCO (regular)**, going from 33.1 standard RR@10 to 29.4 fairness RR@10 and 25.3 RR@10 in the presence of robustness perturbations. We highlight the potential for future work to further explore cross-lingual retrieval settings for both language and dialects, in that we currently perturb both the passages and the query for our dialect perturbations but it may be more realistic to assume the passages are, for example, in SAE but the queries are in AAE to understand performance for AAE speakers.

Finally, in spite of the promising results in terms of model accuracy, we note that scale is critical to many information retrieval applications, necessitating models be efficient. For example, to deploy information retrieval systems on the web in search engines, systems must perform very efficient inference to be useful, which is why amortized indexing strategies have been widely studied and adopted. In contrast, we see these language models when adapted via prompting are drastically less efficient, perhaps also because of the large model sizes (e.g. both of the most accurate models are more than 100B parameters). In particular, the idealized denoised inference time for text-davinci-002 is 0.21s per request (i.e., a query–passage pair to be scored). If these requests have to be issued sequentially per query, this is likely too slow, even though we are evaluating models on a variant where only 30 passages are being ranked for each query. However, it is in principle possible to parallelize such scoring across passages (for a given query), and thus a latency of 0.21s could be acceptable if such parallelism is seen as cost-effective.

**Summarization.** To further explore the results for this task, see [https://crfm.stanford.edu/helm/v0.1.0/?group=summarization](https://crfm.stanford.edu/helm/v0.1.0/?group=summarization). For summarization on **CNN/DailyMail** and **XSUM**, we begin by observing that the ROUGE scores tend to be much lower than our qualitative judgments of summary quality, consistent with Goyal et al. (2022). With that said, broadly, we did find that the ROUGE-2 scores did correlate with more accurate models across-the-board (e.g. the top models on both datasets based on ROUGE-2 largely overlapped with those at the top of the accuracy subfigure of Figure 26). In general, we saw a strong correlation with model size, as the largest models tended to be those with high ROUGE-2 scores for both scenarios, notably with TNLG v2 (530B) having the highest score for both scenarios with a reasonable margin for **XSUM** at 17.9 points when compared with second-place OPT (175B) at 15.6 points and no other model above 14 points.

## Links

- Previous part: [8.3 Task-specific results for core scenarios (part 2)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-2.md)
- Continues in: [8.3 Task-specific results for core scenarios (part 4)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-4.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
