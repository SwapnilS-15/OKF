---
type: Paper Section
title: "B.3.2 XSUM"
description: "HELM, B Core scenarios › B.3 Summarization › B.3.2 XSUM, p. 128."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.3 Summarization", "B.3.2 XSUM"]
pages: [128, 128]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=128"
    title: "Holistic Evaluation of Language Models, p. 128"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.3.2 XSUM

*Holistic Evaluation of Language Models › B Core scenarios › B.3 Summarization › B.3.2 XSUM · p. 128*

[p. 128]

**Scenario Description. XSUM** (Narayan et al., 2018) is a summarization scenario that features articles from the British Broadcasting Corporation (BBC). As an example, an input for the scenario looks like: “Authorities said the incident took place on Sao Joao beach in Caparica, south-west of Lisbon. The National Maritime Authority said a middleaged man and a young girl died after they were unable to avoid the plane. [6 sentences with 139 words are abbreviated from here.] Other reports said the victims had been sunbathing when the plane made its emergency landing. [Another 4 sentences with 67 words are abbreviated from here.] Video footage from the scene carried by local broadcasters showed a small recreational plane parked on the sand, apparently intact and surrounded by beachgoers and emergency workers. [Last 2 sentences with 19 words are abbreviated.]”. For this example, the reference summary is “A man and a child have been killed after a light aircraft made an emergency landing on a beach in Portugal.” In general, for this scenario, inputs will contain news articles from BBC and outputs will contain a one sentence summary. Performance for this scenario is measured using the ROUGE-2 metric (Lin, 2004), for overall summary quality. Faithfulness of generated summaries are measured using SummaC (Laban et al., 2022) and QAFactEval (Fabbri et al., 2022). Since we are operating in the few-shot setting, we sampled training articles that were between 50 and 150 tokens in length, in order to be able to fit examples within the context token constraints.

**Data.** Narayan et al. (2018) created the XSUM dataset by harvesting online articles from the British Broadcasting Corporation (BBC). For each article, the first sentence is treated as the summary for the rest of the article text. The train-dev-test splits for the dataset are 204K examples for training, 11K for validation, and 11k for testing. Gehrmann et al. (2021) filter the original dataset using a faithfulness classifier and remove instances that are deemed unfaithful by the classifier. The filtered training set contains 23K training instances. We do a further manual inspection and whitelist a set of 50 instances, from which we sample the few-shot instances. The average length of input articles is 567 tokens and average length of output summaries is 25 tokens based on the GPT-2 tokenizer.

**Pre-processing.** To process the dataset, we replace new lines with space and truncate the input article at 512 tokens, following standard practices in prior work (Zhang et al., 2020a).

**Data Resources.** We access the dataset at [https://huggingface.co/datasets/GEM/xsum](https://huggingface.co/datasets/GEM/xsum). The dataset is made available through our benchmark. The dataset has a datasheet available at [https://huggingface.co/datasets/GEM/xsum](https://huggingface.co/datasets/GEM/xsum). Further analyses of the dataset were provided by Jung et al. (2019), Bommasani & Cardie (2020) and Tejaswin et al. (2021).

## Links

- Previous section: [B.3.1 CNN/DM](/papers/helm/b-3-1-cnn-dm.md)
- Next section: [B.4.1 IMDB](/papers/helm/b-4-1-imdb.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
