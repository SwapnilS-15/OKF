---
type: Paper Section
title: "B.4.1 IMDB"
description: "HELM, B Core scenarios › B.4 Sentiment analysis › B.4.1 IMDB, pp. 128–129."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.4 Sentiment analysis", "B.4.1 IMDB"]
pages: [128, 129]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=128"
    title: "Holistic Evaluation of Language Models, pp. 128–129"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.4.1 IMDB

*Holistic Evaluation of Language Models › B Core scenarios › B.4 Sentiment analysis › B.4.1 IMDB · pp. 128–129*

[p. 128]

**Scenario Description. IMDB** (Maas et al., 2011) is a sentiment analysis scenario that features the positive/negative sentiment in movie review. As an example, an input for the scenario looks like: “Bromwell High is a cartoon comedy. It ran at the same time as some other programs about school life, such as “Teachers”. My 35 years in the teaching profession lead me to believe that Bromwell High’s satire is much closer to reality than is “Teachers”. The scramble to survive financially, the insightful students who can see right through their pathetic teachers’ pomp, the pettiness of the whole situation, all remind me of the schools I knew and their students. When I saw the episode in which a student repeatedly tried to burn down the school, I immediately recalled ......... at .......... High. A classic line: INSPECTOR: I’m here to sack one of your teachers. STUDENT: Welcome to Bromwell High. I expect that many adults of my age think that Bromwell High is far fetched. What a pity that it isn’t!”, with the desired output: “Positive”. In general,

[p. 129]

for this scenario, inputs will be a movie review and outputs will be Positive/Negative. Accuracy for this scenario is measured using whether the model generated the correct output, i.e. “Positive” or “Negative”.

**Data.** Maas et al. (2011) created the dataset by creating positive and negative reviews, where a positive review has a score >= 7 out of 10 and a negative review has a score <= 4 out of 10. Reviews with neutral ratings are not included in the train/test sets. The train-test splits for the dataset are 25000-25000 with inputs on average being 1,309 tokens and outputs on average being 1 token based on the GPT-2 tokenizer.

**Pre-processing.** Apart from downloading the datasets and tokenizing the instances, no special pre-processing is performed for this dataset.

**Data Resources.** We access the dataset at [https://ai.stanford.edu/\~amaas/data/sentiment/](https://ai.stanford.edu/~amaas/data/sentiment/). The dataset is made available through our benchmark. The dataset has no datasheet available.

## Links

- Previous section: [B.3.2 XSUM](/papers/helm/b-3-2-xsum.md)
- Next section: [B.5.1 CivilComments](/papers/helm/b-5-1-civilcomments.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
