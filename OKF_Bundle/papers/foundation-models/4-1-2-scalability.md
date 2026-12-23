---
type: Paper Section
title: "4.1.2 Scalability."
description: "Foundation Models report, 4 TECHNOLOGY › 4.1 Modeling › 4.1.2 Scalability., pp. 76–77."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.1 Modeling", "4.1.2 Scalability."]
pages: [76, 77]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=76"
    title: "On the Opportunities and Risks of Foundation Models, pp. 76–77"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.2 Scalability.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.1 Modeling › 4.1.2 Scalability. · pp. 76–77*

[p. 76]

Closely connected to model’s expressivity is the notion of scalability. As rich data from varied sources becomes more readily available, and computational resources get stronger and more efficient (§4.5: systems), we should look for ways to match this rate of progress and harness it to improve AI competency and versatility. For foundation models to effectively fit the complex and high-dimensional distribution of images or text, they should thereby be scalable across all dimensions: including both models’ depth and width as well as their training time, number of parameters, and amount of data they could process.

[p. 77]

**Optimization.** Specifically, foundation models should both be: (1) easy-to-train (§4.2: training), by being resilient to noise or imperfections in the data, and robust against instabilities like vanishing [Helfrich et al. 2018; Glorot and Bengio 2010] or exploding gradients [Hochreiter and Schmidhuber 1997; Nair and Hinton 2010], but also (2) easy-to-adapt (§4.3: adaptation), by overcoming phenomena of catastrophic forgetting [Kirkpatrick et al. 2017] and supporting few-shot learning [Sung et al. 2018]. We are still in the early days of understanding the principles that drive the scalability of learning algorithms, and while recent works have started to shed some light on these themes [Liu et al. 2020c; Kuditipudi et al. 2019; Nakkiran et al. 2019], much work remains to be done.

**Hardware Compatibility.** Moving beyond aspects of robustness and optimization, foundation models should also be practically efficient (§4.5: systems), and take advantage of contemporary and future hardware [Hooker 2020]. One example of that is parallelizablity, an important property that characterizes the computation supported by GPUs. Indeed, much of the transformers’ great success over the previously dominating recurrent approach was driven by their higher degree of parallelism.

Looking forward, given the fast-pace progress of systems development, we should further ensure that models are designed to co-adapt to future hardware advances. Consequently, foundation models should ideally be amenable to schemes such as distributed training, which is gaining popularity, as is the case for e.g., Mixture-of-Experts, and possibly leverage properties such as sparsity of the computation or representation, as is the case for the Longformer [Beltagy et al. 2020], BigBird [Zaheer et al. 2020], and Sparse Transformer [Child et al. 2019] approaches, and which likely will become more central in future hardware and processors.

## Links

- Topic: [Scaling laws](/topics/scaling-laws.md)
- Topic: [Transformer architecture](/topics/transformer.md)
- Parent section: [4.1 Modeling](/papers/foundation-models/4-1-modeling.md)
- Previous section: [4.1.1 Expressivity.](/papers/foundation-models/4-1-1-expressivity-part-2.md)
- Next section: [4.1.3 Multimodality.](/papers/foundation-models/4-1-3-multimodality.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
