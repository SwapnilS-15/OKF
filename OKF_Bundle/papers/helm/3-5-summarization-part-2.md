---
type: Paper Section
title: "3.5 Summarization (part 2 of 2)"
description: "HELM, 3 Core scenarios › 3.5 Summarization (part 2 of 2), pp. 22–23."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.5 Summarization"]
pages: [22, 23]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=22"
    title: "Holistic Evaluation of Language Models, pp. 22–23"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.5 Summarization (part 2 of 2)

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.5 Summarization · pp. 22–23*

[p. 22]

**Datasets.** There is a growing collection of summarization datasets, including datasets that capture finergrained and more specific summarization functions (e.g. summarizing multiple documents or conditional on a user query). Bommasani & Cardie (2020) show that there is significant diversity in summarization datasets along several axes, which makes selecting a few datasets to represent summarization rather challenging. Since we are especially interested in model faithfulness in this work (as this is a known failure mode of other neural approaches to summarization), we select the **CNN/DailyMail** (Hermann et al., 2015a) and **XSUM** (Narayan et al., 2018) datasets, which are the most well-studied datasets in the literature on summarization faithfulness. This also ensures domain coverage of news-type data. Importantly, these datasets differ along a central axis studied in summarization: **XSUM** is a dataset with largely abstractive reference summaries (meaning the string overlap between the document and its summary in the dataset is relatively small on average), whereas **CNN/DailyMail** is a dataset with largely extractive reference summaries. However, these datasets do not suffice in representing the full diversity of summarization, and we encourage future work to expand on our benchmark along this axis (e.g. add datasets from domains beyond

[p. 23]

6FHQDULR,0'%
,QSXW&DGG\VKDFN,,GRHV12MXVWLFHIRUWKH
FDGG\VDFNWKLQSORWPRYLHVKRXOGKDYHEHHQ
GHVWUR\HGZKHQWKHVFULSWZDVZULWWHQ
5HIHUHQFHV
Ɣ   3RVLWLYH
Ɣ   1HJDWLYH>FRUUHFW@

Figure 14: Example of sentiment analysis. An example instance for sentiment analysis from IMDB.

news), particularly towards domains where there is greater demand for summaries (see Reiter, 2022). And we especially highlight that these two datasets have been the subject of critique, and that broader change is required for dataset and evaluation design in summarization and natural language generation (Gehrmann et al., 2022b; Reiter, 2022).

## Links

- Previous part: [3.5 Summarization (part 1)](/papers/helm/3-5-summarization-part-1.md)
- Next section: [3.6 Sentiment analysis](/papers/helm/3-6-sentiment-analysis.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
