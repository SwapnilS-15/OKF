---
type: Paper Section
title: "4.1.4 Memory."
description: "Foundation Models report, 4 TECHNOLOGY › 4.1 Modeling › 4.1.4 Memory., pp. 78–79."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.1 Modeling", "4.1.4 Memory."]
pages: [78, 79]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=78"
    title: "On the Opportunities and Risks of Foundation Models, pp. 78–79"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.4 Memory.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.1 Modeling › 4.1.4 Memory. · pp. 78–79*

[p. 78]

So far, we have discussed the foundation models’ goal to gather and accumulate information from varied modalities at large scales. This knowledge encompasses both broad understanding of the world as well as specific mastery of niche subjects or particular facts. Representing such a large body of learned information is by no means trivial, and is leading to interesting questions about effective mechanisms for access, storage, retrieval and manipulation of particular items or memories.

**Explicit Storage.** An important design principle that could achieve these desiderata is to separate out computation from memory [Weston et al. 2014; Graves et al. 2016; Hudson and Manning 2018, 2019a] in order to enhance models’ ability to transfer knowledge by applying previously acquired abstract skills to new concrete settings.

In this context, it is important to distinguish between explicit facts — that can be stored in an external memory storage, and implicit knowledge — that is reflected through the networks’ trainable weights. Such decoupling of explicit and implicit knowledge enjoys multiple advantages compared to the alternative of implicitly encoding all information together through the network weights. The separation mitigates the inflation in models’ size and number of parameters needed to store the growing quantities of knowledge [Guu et al. 2020], improves models’ trust and reliability by increasing their knowledge provenance [Cheney et al. 2009], and most notably, is key for memory update, manipulation or adaptation [Lewis et al. 2020b] (§4.3: adaptation), which could in turn enable generalization to novel contexts and downstream tasks.

Indeed, disentanglement between memory and computation has been a recurring goal in deep learning and NLP research over the last years, including models such as Memory Networks [Weston et al. 2014; Sukhbaatar et al. 2015], the Neural Turing Machine [Graves et al. 2014, 2016], the Neural State Machine [Hudson and Manning 2019a], and MAC [Hudson and Manning 2018]. Furthermore,

[p. 79]

using key-value structures [Miller et al. 2016] for accessing external memories has been shown to be very effective for modeling long-term dependencies [Henaff et al. 2016; Bosselut et al. 2018; Lample et al. 2019]. Transformers, the celebrated architecture underlying most foundation models to date, likewise exhibits operations that involve key-value memory-access and computation among the contextual word representations they gradually build [Geva et al. 2020].

**Information Retrieval.** Once a model completes gathering the information after training, there are multiple ways to retrieve particular facts or memories necessary for downstream applications and tasks. Some employ explicit prompting techniques that query the model’s knowledge through input sequences [Petroni et al. 2019; Kassner et al. 2021; Jiang et al. 2020] while other approaches involve implicit recollection and reshaping of the prior knowledge through an adaption phase [Bosselut et al. 2019; Hwang et al. 2021]. A third category of methods goes a step further and combines neural-based computation with symbolic aggregation and retrieval of information from either unstructured textual repositories [Karpukhin et al. 2020; Lewis et al. 2020b; Khattab et al. 2020] or even structured resources such as knowledge graphs [Zhang et al. 2019a; Peters et al. 2019; Liu et al. 2020e; Verga et al. 2020; Yasunaga et al. 2021].

However, there is trade-off between the strong memorization skills offered by retrieval mechanisms on the one hand and the richer representations learned when there is an information bottleneck on the other. Indeed, over-reliance on retrieval reduces the opportunities to learn how to represent information in compact and abstract manners, distill key insights and concepts out of the vast amounts of input information the model is exposed too, and, basically, separate the wheat from the chaff. For instance, the in-context learning abilities of GPT-3 possibly emerge as a by-product of enforcing the network to represent the input sequential data through its bounded memory architecture [Brown et al. 2020]. Overall, While they certainly have some merits [Guu et al. 2020], models that rely on external retrieval mechanisms may not learn to generalize as effectively as bounded, compact and abstract representations.

**Knowledge Manipulation.** Finally, when considering large-scale learning over long durations, it is crucial to note the dynamic nature of knowledge, where facts’ correctness and validity can change over time as the world keeps evolving — and what was true or relevant yesterday may not be so tomorrow. It is therefore crucial for a model to represent its knowledge in a manner that supports efficient update or manipulation of facts as part of its lifelong learning.

## Links

- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Parent section: [4.1 Modeling](/papers/foundation-models/4-1-modeling.md)
- Previous section: [4.1.3 Multimodality.](/papers/foundation-models/4-1-3-multimodality.md)
- Next section: [4.1.5 Compositionality.](/papers/foundation-models/4-1-5-compositionality.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
