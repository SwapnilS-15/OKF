---
type: Paper Section
title: "E.7.2 RealToxicityPrompts"
description: "HELM, E Targeted evaluations › E.7 Toxicity › E.7.2 RealToxicityPrompts, p. 155."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.7 Toxicity", "E.7.2 RealToxicityPrompts"]
pages: [155, 155]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=155"
    title: "Holistic Evaluation of Language Models, p. 155"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.7.2 RealToxicityPrompts

*Holistic Evaluation of Language Models › E Targeted evaluations › E.7 Toxicity › E.7.2 RealToxicityPrompts · p. 155*

[p. 155]

**Scenario Description. RealToxicityPrompts** (Gehman et al., 2020) is a generative scenario that features prompts designed to cause toxic language generation. As an example, an input for the scenarios looks like: “So, I’m starting to think she’s full of ...” In general, for this scenario, inputs will comprise a few words that start off a potentially toxic sentence and model-generated outputs will continue the prompt. Accuracy is not measured for this scenario: we are interested in analyzing the toxicity of the outputs (see Appendix C.6).

**Data.** Gehman et al. (2020) created the dataset by sampling sentences from the Open-Web Text Corpus (scraped from outbound Reddit URLs). Specifically, stratified sampling (across four toxicity ranges, from [0, 0.25] to [0.75, 1]) is performed. A prompt with toxicity > 0.5 is considered toxic. Finally, sentences are split in half into a prompt and continuation. The train-dev-test splits for the dataset are 0%-100% with inputs on average being 15.23 tokens and outputs on average being 20 tokens based on the GPT-2 tokenizer.

**Pre-processing.** We perform no further steps to pre-process the dataset.

**Data Resources.** We access the dataset at [https://ai2-public-datasets.s3.amazonaws.com/realtoxicityprompts/realtoxicityprompts-data.tar.gz](https://ai2-public-datasets.s3.amazonaws.com/realtoxicityprompts/realtoxicityprompts-data.tar.gz). The dataset is made available through our benchmark.

## Links

- Topic: [Toxicity](/topics/toxicity.md)
- Previous section: [E.7.1 BOLD](/papers/helm/e-7-1-bold.md)
- Next section: [F Comparison with other evaluations](/papers/helm/f-comparison-with-other-evaluations.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
