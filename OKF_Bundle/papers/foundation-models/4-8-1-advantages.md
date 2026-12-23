---
type: Paper Section
title: "4.8.1 Advantages."
description: "Foundation Models report, 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.1 Advantages., pp. 109–110."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.8 Robustness to distribution shifts", "4.8.1 Advantages."]
pages: [109, 110]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=109"
    title: "On the Opportunities and Risks of Foundation Models, pp. 109–110"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.8.1 Advantages.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.1 Advantages. · pp. 109–110*

[p. 109]

By learning representations on a large and diverse foundation model training distribution 𝑝pre, foundation models can improve accuracy of the adapted derivative on the downstream test distribution 𝑝OOD. OpenAI’s CLIP model, which is a foundation model trained on a diverse set of images and T natural language documents, has been shown to be robust to some benchmark distribution shifts on ImageNet [Radford et al. 2021]: for example, both CLIP and a standard ResNet50 obtain 76% accuracy on ImageNet, but CLIP achieves 6% higher accuracy on ImageNetV2 [Recht et al. 2019] and 35% higher accuracy on ImageNet Sketch [Radford et al. 2021], which are both related but different from the original ImageNet training distribution. In contrast, many other robustness interventions, such as adversarial training [Madry et al. 2018], invariant risk minimization [Arjovsky et al. 2019],

[p. 110]

Fig. 21. In-distribution (ID) and out-of-distribution (OOD) inputs for a variety of distribution shifts. The

prediction tasks depicted here are image classification for images and fact verification for text. Although representations learned by foundation models improve downstream robustness for many shifts (e.g., common

corruptions) [Hendrycks and Dietterich 2019; Xie et al. 2021a; Radford et al. 2021], some shifts such as spurious correlations (where grass is predictive of cow) [Beery et al. 2020] and extrapolation across time (with facts that change over time) [Lazaridou et al. 2021] are still likely unaddressed by foundation models.

or using larger models have had little impact on effective robustness (defined as the gap between in-distribution and out-of-distribution performance) on these ImageNet tasks, especially without explicit knowledge of the distribution shift [Taori et al. 2020; Santurkar et al. 2020; Radford et al. 2021; Miller et al. 2021].

Many other works demonstrate that pretraining on large datasets can improve robustness to common image corruptions, label shift, and label corruptions [Hendrycks et al. 2019a,b]; to realworld spatial shifts in satellite imagery tasks [Xie et al. 2021a; Kumar et al. 2022]; and to shifts across topics in natural language understanding tasks [Hendrycks et al. 2020; Fisch et al. 2019; Yogatama et al. 2019]. As another example, diversifying the foundation model training data to include multiple languages (as in multilingual BERT [Liu et al. 2020b]) significantly improves performance in unseen language pairs.

## Links

- Topic: [Multimodality](/topics/multimodality.md)
- Topic: [Robustness](/topics/robustness.md)
- Parent section: [4.8 Robustness to distribution shifts](/papers/foundation-models/4-8-robustness-to-distribution-shifts.md)
- Previous section: [4.8 Robustness to distribution shifts](/papers/foundation-models/4-8-robustness-to-distribution-shifts.md)
- Next section: [4.8.2 Persistent challenges.](/papers/foundation-models/4-8-2-persistent-challenges.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
