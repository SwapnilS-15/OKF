---
type: Paper Section
title: "4.1.5 Compositionality."
description: "Foundation Models report, 4 TECHNOLOGY › 4.1 Modeling › 4.1.5 Compositionality., pp. 79–80."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.1 Modeling", "4.1.5 Compositionality."]
pages: [79, 80]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=79"
    title: "On the Opportunities and Risks of Foundation Models, pp. 79–80"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.5 Compositionality.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.1 Modeling › 4.1.5 Compositionality. · pp. 79–80*

[p. 79]

Compositionality can be defined as the principle according to which the meaning of the whole is derived from the meaning of its constituent parts, and the rules applied to combine them [Janssen and Partee 1997; Bottou 2014]. It is a crucial ingredient of human intelligence [Lake et al. 2017], underlying our capabilities to plan, reason and learn readily and efficiently from a handful of examples. Compositionality may hold the key to achieve out-of-distribution — or specifically — combinatorial generalization. Drawing on classic ideas from symbolic AI, it encourages and enhances desirable properties within neural networks, such as interpretability, controllability and dataefficiency [Lake et al. 2017], and can take different forms, characterizing variety of elements:

**Model.** Compositionality can be reflected at the model level, in terms of its architectural properties, structure, and degree of modularity — which can increase training and inference efficiency of large neural models [Shazeer et al. 2017]. It also links to themes of interpretability and multimodality, as it relates to the interfaces between the different modules the model is composed of, what modes of interactions they employ, and how transparent they are.

[p. 80]

**Computation.** Models such as Module Networks [Andreas et al. 2016] and Mixture-of-Experts [Shazeer et al. 2017] go further along this direction, exhibiting not only structural modularity, but also compositional computation, supported by the specialization of sub-networks to different operations, in a manner that adapts and tailors the model behavior to the input at hand. While some methods rely on concatenation of hand-engineered modules [Andreas et al. 2016], alternative approaches enable the network specialization to naturally emerge through learning [Shazeer et al. 2017]. Other models, such as MAC [Hudson and Manning 2018] and Dynamic Memory Networks [Xiong et al. 2016] perform an explicit iterative computation, where a given task is decomposed into multiple reasoning steps, performed one by one, manifesting sequential progression from a set of initial facts to novel inferences and conclusions.

**Training & Data.** Not only can the model or its computation be compositional, but so can be the data or training processes too [Andreas 2020]. Instead of training one model over a complete dataset, one could split, or decompose it into subsets, train different models on each one independently, and ultimately recombine them at test time through various ensemble techniques [Dietterich 2000]. Such approaches could have far-reaching implications on the training and deployment procedures of foundation models, in both practical and even societal regards.

**Representation.** We have discussed compositionality of different elements, such as the model, the computation, the training schemes or the data. But most notably, the learned representation itself, which emerges over the course of the model training and adaptation, can also be compositional [Andreas 2019]. Indeed, a promising manner to represent knowledge is through structured, potentially graph-based, object-oriented representations [Zhang et al. 2019a; Wang et al. 2021a], that center around identifying entities and event nodes and forming connections, analogies and relation edges among them. It reflects a natural way to organize information about the world, where inputs from different modalities can be channeled and aggregated around semantic multi-faceted concepts. Such representations could support multi-hop reasoning and inference [Washington et al. 1995; Sun et al. 2020b; Yu et al. 2020c], and potentially also enable stronger out-of-distribution generalization through recombination.

However, compositionality can also hinder the expressivity of the representation, and impede its capacity to account for idiosyncrasies, exceptions, and contextual correlations [Misra et al. 2017a]. In other words, the whole can sometimes be greater than the sum of its parts, where for instance, red wine is not the same as red onion. But while many approaches that have dominated over the last decade tend to focus mostly on one end of the spectrum, and learn monolithic distributed representations, we believe that exploring manners to reach a better balance between contextuality and compositionality is a promising avenue for future research.

## Links

- Parent section: [4.1 Modeling](/papers/foundation-models/4-1-modeling.md)
- Previous section: [4.1.4 Memory.](/papers/foundation-models/4-1-4-memory.md)
- Next section: [4.1.6 Summary.](/papers/foundation-models/4-1-6-summary.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
