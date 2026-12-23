---
type: Paper Section
title: "4.8 Robustness to distribution shifts"
description: "Foundation Models report, 4 TECHNOLOGY › 4.8 Robustness to distribution shifts, p. 109."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.8 Robustness to distribution shifts"]
pages: [109, 109]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=109"
    title: "On the Opportunities and Risks of Foundation Models, p. 109"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.8 Robustness to distribution shifts

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.8 Robustness to distribution shifts · p. 109*

[p. 109]

Authors: Sang Michael Xie, Ananya Kumar, Rohan Taori, Tony Lee, Shiori Sagawa, Pang Wei Koh, Tatsunori Hashimoto

Real-world ML systems need to be robust to distribution shifts — they should work well on test distributions which differ from the train distribution. High-stakes applications such as poverty mapping in under-resourced countries [Xie et al. 2016; Jean et al. 2016], self-driving cars [Yu et al. 2020a; Sun et al. 2020a], and medical diagnosis [AlBadawy et al. 2018; Dai and Gool 2018] all require models that generalize well to circumstances not seen in the training data, e.g., test examples from different countries, under different driving conditions, or from different hospitals. Prior work has shown that these types of distribution shifts can cause large drops in performance even in state-of-the-art models [Blitzer et al. 2006; Daumé III 2007; Sugiyama et al. 2007; Ganin and Lempitsky 2015; Peng et al. 2019; Kumar et al. 2020a; Arjovsky et al. 2019; Szegedy et al. 2014; Hendrycks and Dietterich 2019; Sagawa et al. 2020a; Recht et al. 2019; Abney 2007; Ruder and Plank 2018; Geirhos et al. 2018; Kumar et al. 2020b; Yu et al. 2020b; Geirhos et al. 2020; Xie et al. 2021a; Koh et al. 2021].

In this section, we consider the role of foundation models on robustness to distribution shifts. A foundation model is trained on a large and diverse unlabeled dataset sampled from a distribution 𝑝pre and can be adapted to many downstream tasks. For each downstream task T, the foundation model is adapted to labeled training data sampled from an in-distribution (ID) training distribution 𝑝ID, and then evaluated on an out-of-distribution (OOD) test distribution 𝑝T T OOD. For example, a poverty prediction model [Xie et al. 2016; Jean et al. 2016] may be pretrained on unlabeled satellite data from across the world to learn useful features for all countries, then fine-tuned on labeled examples from Nigeria, and finally evaluated in Malawi where labeled examples are scarce.

We argue that 1) foundation models are a particularly promising approach to robustness. Existing work shows that pretraining on unlabeled data is an effective, general-purpose way to improve accuracy on OOD test distributions, in contrast to many robustness interventions which are constrained to narrow types of distribution shifts. However, we also discuss why 2) foundation models may not always mitigate distribution shifts, such as shifts due to spurious correlations or changes over time. Finally, 3) we outline several research directions to leverage and improve foundation models for robustness.

We note that one of the ways in which foundation models lead to improved extrapolation is by providing inductive biases (via model initialization) for the adapted model, which are learned on a diverse dataset that extends beyond the downstream training data. However, this same inductive bias can also encode harmful associations from the pretrained data and lead to representational and allocational harms in the presence of distribution shift. See §4.6: data and §5.1: fairness for further discussion of such harms and methods for mitigation.

## Links

- Topic: [Robustness](/topics/robustness.md)
- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Subsection: [4.8.1 Advantages.](/papers/foundation-models/4-8-1-advantages.md)
- Subsection: [4.8.2 Persistent challenges.](/papers/foundation-models/4-8-2-persistent-challenges.md)
- Subsection: [4.8.3 Opportunities.](/papers/foundation-models/4-8-3-opportunities-part-1.md)
- Previous section: [4.7.2 Opportunities.](/papers/foundation-models/4-7-2-opportunities.md)
- Next section: [4.8.1 Advantages.](/papers/foundation-models/4-8-1-advantages.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
