---
type: Paper Section
title: "4.1.1 Expressivity. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.1 Modeling › 4.1.1 Expressivity. (part 2 of 2), p. 76."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.1 Modeling", "4.1.1 Expressivity."]
pages: [76, 76]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=76"
    title: "On the Opportunities and Risks of Foundation Models, p. 76"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.1 Expressivity. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.1 Modeling › 4.1.1 Expressivity. · p. 76*

[p. 76]

This contrast captures a more general trade-off between task-specialization and expressivity: models with stronger structural priors can leverage them to improve sample efficiency on the particular tasks that benefit from these assumptions; while conversely, models that integrate weaker inductive biases learn more slowly, but can in turn scale to higher volumes of data and adapt to a diverse set of domains, since they do not rely on restrictive or task-specific suppositions. As both data and compute turn more accessible, we observe that the exploration of models with a minimal set of inductive biases that can “let the data speak for itself" seems to serve as a more promising approach for future research in the field.

**Challenges & Future Directions.** Notwithstanding the stellar progress and accomplishments of neural networks in general, and foundation models in particular, in terms of expressivity, notable challenges still remain. Leading approaches [Choromanski et al. 2020; Dosovitskiy et al. 2020] keep struggling with modeling of extremely long-range dependencies, such as those occurring in books, movies, or even DNA sequences, which may be attributed to the quadratic computation of contemporary transformer-based approaches [Wang et al. 2020c; Lin et al. 2021].

This challenge essentially reflects the trade-off between efficiency and expressivity: where explicit modeling of long-distance interactions through short and direct computation paths improves expressivity on the one hand, but comes at the expense of scalability due to computation entailed by the increased connectivity on the other [Child et al. 2019; Kitaev et al. 2020; Choromanski et al. 2020]. Models such as the GANformer [Hudson and Zitnick 2021] and the Perceiver [Jaegle et al. 2021b,a] explore ways to balance these two properties and propose transformers with linear complexity that rely on bipartite or bottleneck attention, so to improve computational efficiency while maintaining high-expressivity. We believe that identifying an effective equilibrium between these two objectives offers an interesting avenue for future research.

Another important research direction relates to the expansion of foundation models, which, so far, have mainly focused on the language domain [Peters et al. 2018; Devlin et al. 2019; Brown et al. 2020], to different modalities, such as the structural [Scarselli et al. 2008; Veličković et al. 2017] and perceptual [Tolstikhin et al. 2021; Jaegle et al. 2021b; Tan and Le 2021], each involving a unique set of associated challenges. Likewise, we believe that exploring architectures for reasoning (§2.4: reasoning), which demands iterative computation chains and interaction with symbolic information, constitutes a valuable goal for future foundation models research.

## Links

- Previous part: [4.1.1 Expressivity. (part 1)](/papers/foundation-models/4-1-1-expressivity-part-1.md)
- Next section: [4.1.2 Scalability.](/papers/foundation-models/4-1-2-scalability.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
