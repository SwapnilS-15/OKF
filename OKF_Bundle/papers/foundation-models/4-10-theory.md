---
type: Paper Section
title: "4.10 Theory"
description: "Foundation Models report, 4 TECHNOLOGY › 4.10 Theory, p. 118."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.10 Theory"]
pages: [118, 118]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=118"
    title: "On the Opportunities and Risks of Foundation Models, p. 118"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.10 Theory

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.10 Theory · p. 118*

[p. 118]

Authors: Aditi Raghunathan, Sang Michael Xie, Ananya Kumar, Niladri Chatterji, Rohan Taori, Tatsunori Hashimoto, Tengyu Ma

Rigorous mathematical theory plays a foundational role in many engineering and science disciplines (e.g., information theory in electrical engineering). We believe that theory of foundation models can be particularly beneficial in guiding technical decisions and innovations because of the huge computational costs associated with experimenting on foundation models. In addition, theoretical insights help elucidate fundamental limitations and explain surprising empirical phenomena. However, the community currently has a limited theoretical understanding of foundation models, despite much recent progress [Arora et al. 2019b; HaoChen et al. 2021a; Wei et al. 2021, 2020b; Zhang and Hashimoto 2021; Saunshi et al. 2020b; Dao et al. 2019; Tosh et al. 2020, 2021; Cai et al. 2021; Lee et al. 2020a; Zimmermann et al. 2021; Bansal et al. 2020; Wang and Isola 2020; Tsai et al. 2020; Tian et al. 2020a,b; Tripuraneni et al. 2020; Du et al. 2020].

Deep neural networks form the backbone of foundation models. Even in the well-studied supervised learning setting, where the train and test scenarios have the same distribution, there are numerous open questions around deep nets such as understanding non-convex optimization, the implicit regularization effect of optimizers, and expressivity. Foundation models raise questions that significantly go beyond the supervised deep learning setting. The core problem in theoretically analyzing foundation models is understanding why training on one distribution with a possibly unsupervised/self-supervised loss leads to good adaptation performance on different downstream distributions and tasks.

We will discuss an intuitive modularization to analyze foundation models that lays bare the connections between supervised learning and foundation models, concrete and core technical questions, and some promising theoretical tools to address these questions. These new core questions can provide useful insight into foundation models and can be studied in parallel to supervised deep learning theory. While we focus on analyzing the downstream performance, the proposed modularization and tools could prove useful to analyze other metrics of interest such as robustness to distribution shifts (§4.8: robustness) and security (§4.7: security).

Fig. 22. The analysis of foundation models from pretraining on diverse data to downstream performance on adapted tasks involves capturing the relation between different loss terms as shown above. The main challenge is to analyze the highlighted pretraining-adaptation interface which requires reasoning carefully about the population losses in addition to the model architecture, losses and data distributions of the pretraining and adaptation stages (§4.10.2: theory-interface). Analysis of generalization and optimization largely reduces to their analysis in standard supervised learning.

87The theory for foundation models closely relates to, but also goes beyond the theory for transfer learning (which is itself an underexplored area): foundation models are possibly trained with unlabeled data and will be adapted to many or all natural tasks, whereas transfer learning typically studies labeled source tasks and a fixed number of target tasks.

## Links

- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Subsection: [4.10.1 Theoretical formulations and modularizations.](/papers/foundation-models/4-10-1-theoretical-formulations-and-modularizations-part-1.md)
- Subsection: [4.10.2 Why is the pretraining-adaptation interface interesting?.](/papers/foundation-models/4-10-2-why-is-the-pretraining-adaptation-interface-inte-part-1.md)
- Subsection: [4.10.4 Challenge: appropriate data assumptions and mathematical tools.](/papers/foundation-models/4-10-4-challenge-appropriate-data-assumptions-and-mathe.md)
- Previous section: [4.9.4 Conclusion.](/papers/foundation-models/4-9-4-conclusion.md)
- Next section: [4.10.1 Theoretical formulations and modularizations.](/papers/foundation-models/4-10-1-theoretical-formulations-and-modularizations-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
