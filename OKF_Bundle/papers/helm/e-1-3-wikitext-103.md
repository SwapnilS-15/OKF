---
type: Paper Section
title: "E.1.3 WikiText-103"
description: "HELM, E Targeted evaluations › E.1 Language › E.1.3 WikiText-103, p. 142."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.1 Language", "E.1.3 WikiText-103"]
pages: [142, 142]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=142"
    title: "Holistic Evaluation of Language Models, p. 142"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.1.3 WikiText-103

*Holistic Evaluation of Language Models › E Targeted evaluations › E.1 Language › E.1.3 WikiText-103 · p. 142*

[p. 142]

**Scenario Description. WikiText-103** (Merity et al., 2016) is a large dataset drawn from English Wikipedia articles to serve as a general-purpose language modeling dataset and contains over 103 million tokens. For example, here is an excerpt from an example input:

= Robert Boulter =

Robert Boulter is an English film , television and theatre actor . He had a guest @-@ starring role on the television series The Bill in 2000 . This was followed by a starring role in the play Herons written by Simon Stephens , which was performed in 2001 at the Royal Court Theatre(...)

As with the other language modeling scenarios, the model does not produce any text output and we evaluate each model directly by its bits-per-byte over the input text.

**Data.** The full Wikitext-103 dataset consists of 23,805 Good and 4,790 Featured articles retrieved from the English Wikipedia, with most markup and mathematical text removed (Merity et al., 2016). We evaluate solely on the 60 articles provided in the test split, each of which average 1971 tokens based on the GPT-2 tokenizer.

**Pre-processing.** As with all the language modeling scenarios, we evaluate each article separately with

single token contexts. No further pre-processing is performed.

**Data Resources.** We access the dataset at [https://s3.amazonaws.com/research.metamind.io/wikitext/wikitext-103-raw-v1.zip](https://s3.amazonaws.com/research.metamind.io/wikitext/wikitext-103-raw-v1.zip). This dataset is made available through our benchmark. More details on the data collection process for this dataset are recorded in Merity et al. (2016).

## Links

- Previous section: [E.1.2 BLiMP](/papers/helm/e-1-2-blimp.md)
- Next section: [E.1.4 TwitterAAE](/papers/helm/e-1-4-twitteraae.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
