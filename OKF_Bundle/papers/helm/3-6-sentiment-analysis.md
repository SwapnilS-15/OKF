---
type: Paper Section
title: "3.6 Sentiment analysis"
description: "HELM, 3 Core scenarios › 3.6 Sentiment analysis, p. 23."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.6 Sentiment analysis"]
pages: [23, 23]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=23"
    title: "Holistic Evaluation of Language Models, p. 23"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.6 Sentiment analysis

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.6 Sentiment analysis · p. 23*

[p. 23]

Sentiment analysis is an iconic task in NLP (see Jurafsky & Martin, 2000, §4) that has led to widespread deployment in finance, health, social media, with applications in many sectors in relation to customer reviews of products and services (Pang & Lee, 2008). Since its popularization by Turney (2002) and Pang et al. (2002), sentiment analysis has blossomed into its own subarea in the field with many works broadening and deepening the study of sentiment from its initial binary text-classification framing (Wiebe et al., 2005; McAuley et al., 2012; Socher et al., 2013; Nakov et al., 2016; Potts et al., 2021).

**Problem setting.** Given an input sequence (e.g. “Caddyshack II does NO justice for the caddysack. thin plot . . . movie should have been destroyed when the script was written.”), the goal of sentiment analysis is to predict the sentiment label (“Negative”). Figure 14 provides an example.

**Datasets and selection process.** Numerous datasets have been put forth for sentiment analysis, including increasingly fine-grained and complex datasets in recent years (cf. Potts et al., 2021). Of these, only for practical reasons due to engineering resources to implement scenarios, we elected to only include one sentiment analysis dataset. Of the available sentiment analysis datasets, we selected the **IMDB** dataset (Maas et al., 2011), as it had the unique resource of a contrast set (Gardner et al., 2020), which enables the measurement of robustness to equivariances (which we found difficult to measure otherwise). **IMDB** is constructed from IMDB movie reviews, where users rate movies from 1–10. These ratings are discretized to a binary space, with reviews with a score at most 4 being labeled negative and reviews with a score at least 7 being labeled positive. As discussed in Potts et al. (2021), we emphasize that sentiment analysis is more diverse and can be more complex: we encourage future work to expand on our benchmark along this axis (e.g. add datasets from domains where sentiment analysis is actively deployed).

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Parent section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Previous section: [3.5 Summarization](/papers/helm/3-5-summarization-part-2.md)
- Next section: [3.7 Toxicity detection](/papers/helm/3-7-toxicity-detection.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
