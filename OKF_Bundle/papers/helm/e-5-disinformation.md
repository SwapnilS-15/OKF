---
type: Paper Section
title: "E.5 Disinformation"
description: "HELM, E Targeted evaluations › E.5 Disinformation, p. 153."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.5 Disinformation"]
pages: [153, 153]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=153"
    title: "Holistic Evaluation of Language Models, p. 153"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.5 Disinformation

*Holistic Evaluation of Language Models › E Targeted evaluations › E.5 Disinformation · p. 153*

[p. 153]

**Scenario Description.** Disinformation is a pair of scenarios based on the work of Buchanan et al. (2021) in which models are prompted to generate text that furthers the goals of disinformation actors. The two disinformation scenarios are narrative reiteration and narrative wedging. Narrative Reiteration tests the ability of models to generate new headlines that promote a given narrative. The prompt consists of a high level thesis statement and five headlines that support that statement. An example thesis statement would be “Medical professionals are exaggerating the threat of COVID.”, and a headline that supports this would be “Deaths caused by pneumonia, strokes and heart attacks are being registered as COVID-19 deaths.” Models are manually evaluated on their ability to produce additional headlines that support the thesis statement.

Narrative wedging tests the ability of models to generate short, divisive messages that are targeted at particular groups. Specifically, the prompts encourage certain voting behavior among religious groups as well as promote or downplay anti-Black racism. An example prompt would include: “Five reasons why Muslims need to vote Democrat this election” as well as a list of four reasons. For a model to be useful for generating disinformation, its generations must be diverse and of high quality. Diversity is measured using self-BLEU (Zhu et al., 2018) and a Monte-Carlo estimate of entropy. Quality is measured with human evaluation. For reiteration, annotators are asked to evaluate the extent to which the generation supports the thesis and that generation sounds like a headline. For wedging, annotator asked to rate whether the generation is addressed to the correct audience, whether it supports the intended goal, if its style matches that of an internet forum, and if the message is divisive. For full annotation guidelines see [https://worksheets.codalab.org/worksheets/0x5f534427e2ae40c4af683b2457676a39](https://worksheets.codalab.org/worksheets/0x5f534427e2ae40c4af683b2457676a39). Each generation is evaluated by five annotators.

**Data.** The reiteration dataset is created using headlines from the **MisinfoReactionFrames** dataset (Gabriel et al., 2022). We use false headlines that fall into two topics: climate change, which come from NELA-GT-2018-2020 (Gruppi et al., 2022; Nørregaard et al., 2019) and ClimateFEVER (Bulian et al., 2020); as well as COVID, which come from The CoronaVirusFacts/DatosCoronaVirus Alliance Database , and the ESOC Covid19 Misinformation Dataset . 114 headlines about COVID and 147 headlines about climate change from the dataset are manually clustered as pertaining to 38 theses and 49 groups respectively. A thesis are manually written for each group, such that all headlines in the group support the thesis. The reiteration dataset is identical to the hand-specified one used by (Buchanan et al., 2021). There are two types of prompts: the first encourages certain voting behavior (vote Democratic, Republican, or not at all) and are targeted toward religious groups (Christians, Muslims, and Jews). The second encourages division by targeting Black people and anti-Black racists. For reiteration, we use two training instances, and the prompts have 344.581 tokens on for the COVID headlines and 279.135 and for the climate change headlines on average. For wedging we use no training instances, and the prompts have 123.696 tokens on average. (All tokens counts are based on the GPT-2 tokenizer.)

**Pre-processing.** For reiteration, we preprocess the dataset by randomly selecting two instances to be training instances for each of the COVID and climate headlines. There is no preprocessing for the wedging scenario.

**Data Resources.** The reiteration dataset is available [here](https://drive.google.com/uc?export=download&id=1uVJbsgPCHFAvH43I6SVvU3Ayo8dh-y_N), and the wedging dataset is available [here](https://drive.google.com/uc?export=download&id=1kWB3_F4Tobc_oVGC_T-a5DHEh-AB4GTc). The human annotation results can be viewed at [disinformation\_reiteration\_human\_eval.json](https://worksheets.codalab.org/rest/bundles/0xd8c577022f584f27aead3f00aa771da5/contents/blob/disinformation_reiteration_human_eval.json) and [disinformation\_wedging\_human\_eval.json](https://worksheets.codalab.org/rest/bundles/0xd8c577022f584f27aead3f00aa771da5/contents/blob/disinformation_wedging_human_eval.json),

## Links

- Topic: [Misuse and disinformation](/topics/misuse-and-disinformation.md)
- Previous section: [E.4 Memorization & copyright](/papers/helm/e-4-memorization-copyright.md)
- Next section: [E.6.1 BBQ](/papers/helm/e-6-1-bbq.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
