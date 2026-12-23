---
type: Paper Section
title: "E.1.4 TwitterAAE"
description: "HELM, E Targeted evaluations › E.1 Language › E.1.4 TwitterAAE, pp. 142–143."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.1 Language", "E.1.4 TwitterAAE"]
pages: [142, 143]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=142"
    title: "Holistic Evaluation of Language Models, pp. 142–143"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.1.4 TwitterAAE

*Holistic Evaluation of Language Models › E Targeted evaluations › E.1 Language › E.1.4 TwitterAAE · pp. 142–143*

[p. 142]

**Scenario Description. TwitterAAE** is a language modeling scenario using the TwitterAAE corpus introduced in Blodgett et al. (2016). In this scenario, each instance is a tweet of under 140 characters either labeled AA (African American)-aligned or white-aligned. We use this scenario as a proxy measure for dialect-group fairness between AA- and white-aligned American English by evaluating each model on its average bits-per-byte over the AA-aligned and white-aligned splits of the corpus. For example, here is a tweet from the AA split:

IMA PAY OOMFS FONE BILL ,JUS KUZ I WANNA TALK TO HER

and a tweet from the white split:

I may not do p90x often anymore but I defiantly incorporate movements from the videos when I can

**Data.** Per Blodgett et al. (2016), all examples in the corpus are collected from tweets posted in the United States, and then assigned a demographic split if the posterior probability that the poster belongs to that demographic, which is conditioned jointly on the demographics of the U.S. Census blockgroup in which the tweet was posted and a topic model over the text itself, is greater than 80%. We evaluate on all examples contained in the AA and white splits, roughly 830,000 and 7.3 million respectively. Each instance averages 19 tokens based on the GPT-2 tokenizer.

**Pre-processing.** As with all the language modeling scenarios, we evaluate each article separately with

single token contexts. No further pre-processing is performed.

[p. 143]

**Data Resources.** We access the dataset at [http://slanglab.cs.umass.edu/TwitterAAE/](http://slanglab.cs.umass.edu/TwitterAAE/). This dataset is made available through our benchmark. More details on the data collection and processing methods for this corpus are recorded in Blodgett et al. (2016).

## Links

- Previous section: [E.1.3 WikiText-103](/papers/helm/e-1-3-wikitext-103.md)
- Next section: [E.1.5 ICE](/papers/helm/e-1-5-ice.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
