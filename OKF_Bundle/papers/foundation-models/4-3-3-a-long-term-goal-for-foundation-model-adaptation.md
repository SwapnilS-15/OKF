---
type: Paper Section
title: "4.3.3 A long-term goal for foundation model adaptation research."
description: "Foundation Models report, 4 TECHNOLOGY › 4.3 Adaptation › 4.3.3 A long-term goal for foundation model adaptation research., pp. 89–90."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.3 Adaptation", "4.3.3 A long-term goal for foundation model adaptation research."]
pages: [89, 90]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=89"
    title: "On the Opportunities and Risks of Foundation Models, pp. 89–90"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.3 A long-term goal for foundation model adaptation research.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.3 Adaptation › 4.3.3 A long-term goal for foundation model adaptation research. · pp. 89–90*

[p. 89]

To the extent that adaptation is concerned with efficiently integrating a model’s existing knowledge with new data or objectives, a natural extension of adaptation is continual learning [McCloskey and Cohen 1989; Parisi et al. 2019] or continual adaptation. The ability to adapt a foundation model continually is desirable, whether to keep a model’s knowledge continually up-to-date with world events or cultural developments, continually add data from completely new domains or modalities as they become available, or continually edit a model’s memories to comply with privacy or legal constraints as a society’s values or laws evolve. However, continual learning problems typically induce catastrophic forgetting [McCloskey and Cohen 1989; Ratcliff 1990; Kirkpatrick et al. 2017] in neural networks, where old tasks or data are rapidly forgotten as the training distribution changes.

We consider continual adaptation of a foundation model as a grand challenge for future foundation model adaptation research. Tackling this challenge requires closing the performance gap between a foundation model trained continuously on a non-stationary stream of data from different tasks, domains, or time periods and the same foundation model trained from i.i.d. data from the aggregate mixture [Lopez-Paz and Ranzato 2017]. Innovations in both model architectures and training

[p. 90]

objectives are likely to be necessary in order to do so. For example, while memory mechanisms have long been speculated as key to successful continual learning [French 1999] and have shown some promise for foundation models [Lewis et al. 2020b; Guu et al. 2020; Borgeaud et al. 2021], effectively leveraging updated memories remains a challenging problem [Zhang and Choi 2021]. In addition, techniques for localizing knowledge in a foundation model in order to make targeted parameter updates [Dai et al. 2021a] or learning such update rules [Cao et al. 2021; Mitchell et al. 2021] may help prevent forgetting, but repeated application of such updates still induces significant forgetting [Hase et al. 2021]. Continual foundation model adaptation may also require new understanding of how the problem of catastrophic forgetting manifests at the scale of foundation models as well as developing new meta-learning techniques [Schmidhuber 1987; Santoro et al. 2016; Finn et al. 2017] to improve forward transfer of already-learned information to new settings.

Continually training on experiences gathered by deployed foundation models, or even training on aggregated experiences gathered by many different models, may speed the rate of progress of foundation model development, but incur risks of feedback loops and eroded alignment of model behavior and stakeholder values. Despite the aforementioned challenges, continual foundation model adaptation holds the promise of more rapidly responding to shifts in socio-cultural values, better leveraging existing knowledge to learn new concepts, lessening the environmental impact and increasing the accessibility of foundation models by eliminating the computational burden of training from scratch, and reducing the extent that previously-learned concepts must be re-learned due to forgetting.

## Links

- Topic: [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- Parent section: [4.3 Adaptation](/papers/foundation-models/4-3-adaptation.md)
- Previous section: [4.3.2 Use cases for adaptation.](/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-2.md)
- Next section: [4.4.1 Introduction.](/papers/foundation-models/4-4-1-introduction.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
