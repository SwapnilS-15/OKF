---
type: Paper Section
title: "4.8.2 Persistent challenges."
description: "Foundation Models report, 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.2 Persistent challenges., pp. 110–111."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.8 Robustness to distribution shifts", "4.8.2 Persistent challenges."]
pages: [110, 111]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=110"
    title: "On the Opportunities and Risks of Foundation Models, pp. 110–111"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.8.2 Persistent challenges.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.2 Persistent challenges. · pp. 110–111*

[p. 110]

Despite promising signs that foundation models will result in substantial improvements to robustness, we anticipate that foundation models are not a panacea for distribution shifts. We discuss this in the context of two broad categories of distribution shifts below.

**Spurious correlations.** Spurious correlations are statistical correlations between features and labels with predictive power on the training distribution but not on the test distribution [Heinze-Deml and Meinshausen 2017; Arjovsky et al. 2019; Sagawa et al. 2020a]. Well-known examples include reliance on background color for object recognition [Xiao et al. 2020], surgical markers for medical diagnostics [Winkler et al. 2019], annotator biases in crowdsourced data [Tsuchiya 2018; Gururangan et al. 2018; Poliak et al. 2018; Geva et al. 2019], and demographic biases [Abid et al. 2021; Nadeem et al. 2021; Gehman et al. 2020]. Models learn these spurious correlations largely because the foundation model training and adaptation data exhibit these biases [Nagarajan et al.

[p. 111]

2020; Gehman et al. 2020], and this issue cannot simply be addressed with larger models [Sagawa et al. 2020b].

Foundation models may exacerbate or mitigate the effects of spurious correlations, but this depends on the nature of the particular downstream task and its relation to the foundation model training data and algorithm. By training with a diverse dataset, foundation models may improve robustness to spurious correlations that are found only in a subset of the training data: e.g., existing studies find that pretrained language models can avoid spurious correlations by quickly learning from counterexamples to the spurious correlations [Tu et al. 2020]. However, foundation models can also exacerbate the issue by introducing biases present in the foundation model training data, as observed for demographic biases in GPT-3 and other NLP models [Abid et al. 2021; Nadeem et al. 2021; Gehman et al. 2020]. Moreover, training at scale alone need not fully address the root issue of identifying and not relying on the features that are predictive on the downstream training set but not on the downstream test set [Heinze-Deml and Meinshausen 2017]. Addressing these challenges will require us to understand and manage the inductive bias from foundation model training and develop adaptation algorithms that are resistant to learning spurious correlations.

**Extrapolation and temporal drift.** Finally, the few- and zero-shot capabilities of foundation models will mean that these models will increasingly be used far beyond the training distribution. While large-scale foundation model training can help with certain forms of extrapolation to new distributions [Papadimitriou and Jurafsky 2020], there may be limits to their extrapolation capabilities. For example, existing language models cannot handle changes to world knowledge or language change without re-training [Lazaridou et al. 2021; Dhingra et al. 2021], zero-shot transfer in CLIP suffers greatly in satellite image domains [Radford et al. 2021], and ImageNet pretraining does not substantially improve the performance of large models on medical images [Raghu et al. 2019; Ke et al. 2021]. We believe that foundation models cannot be assumed to automatically extrapolate within a given modality (e.g., all images), and it will become increasingly important to define and separate the forms of extrapolation that are newly enabled by foundation models from those that remain out of reach. Though existing taxonomies for distribution shifts have been proposed in generality [Quiñonero-Candela et al. 2009; Ye et al. 2021], fully understanding and defining the types of distribution shifts for which foundation models are effective is a major open problem for robustness research.

## Links

- Topic: [Robustness](/topics/robustness.md)
- Parent section: [4.8 Robustness to distribution shifts](/papers/foundation-models/4-8-robustness-to-distribution-shifts.md)
- Previous section: [4.8.1 Advantages.](/papers/foundation-models/4-8-1-advantages.md)
- Next section: [4.8.3 Opportunities.](/papers/foundation-models/4-8-3-opportunities-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
