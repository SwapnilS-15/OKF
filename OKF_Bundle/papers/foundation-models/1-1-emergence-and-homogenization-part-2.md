---
type: Paper Section
title: "1.1 Emergence and homogenization (part 2 of 3)"
description: "Foundation Models report, 1 INTRODUCTION › 1.1 Emergence and homogenization (part 2 of 3), pp. 4–5."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.1 Emergence and homogenization"]
pages: [4, 5]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=4"
    title: "On the Opportunities and Risks of Foundation Models, pp. 4–5"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 Emergence and homogenization (part 2 of 3)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.1 Emergence and homogenization · pp. 4–5*

[p. 4]

The importance of the availability of data and the ability to harness it cannot be underestimated. Transfer learning with annotated datasets has been common practice for at least a decade, for example, pretraining on the ImageNet dataset [Deng et al. 2009] for image classification in the computer vision community. However, the non-trivial cost of annotation imposes a practical limit on the benefits of pretraining.

In self-supervised learning on the other hand, the pretraining task is derived automatically from unannotated data. For example, the masked language modeling task used to train BERT [Devlin et al. 2019] is to predict a missing word in a sentence given its surrounding context (e.g., I like sprouts). Self-supervised tasks are not only more scalable, only depending on unlabeled data, but they are designed to force the model to predict parts of the inputs, making them richer and potentially more useful than models trained on a more limited label space.

Interestingly, self-supervised learning was dominant in the early days of deep learning [Hinton et al. 2006], but was for a decade largely overtaken by pure supervised learning as labeled datasets became larger.

[p. 5]

There had been considerable progress in self-supervised learning dating back to word embeddings [Turian et al. 2010; Mikolov et al. 2013; Pennington et al. 2014], which associated each word with a context-independent vector, provided the basis for a wide range of NLP models. Shortly thereafter, self-supervised learning based on autoregressive language modeling (predict the next word given the previous words) [Dai and Le 2015] became popular. This produced models that represented words in context, such as GPT [Radford et al. 2018], ELMo [Peters et al. 2018], and ULMFiT [Howard and Ruder 2018].

The next wave of developments in self-supervised learning — BERT [Devlin et al. 2019] GPT-2 [Radford et al. 2019], RoBERTa [Liu et al. 2019], T5 [Raffel et al. 2019], BART [Lewis et al. 2020a] — quickly followed, embracing the Transformer architecture, incorporating more powerful deep bidirectional encoders of sentences, and scaling up to larger models and datasets.

While one can view this last wave of technical developments purely through the lens of self-supervised learning, there was a sociological inflection point around the introduction of BERT. Before 2019, self-supervised learning with language models was essentially a subarea in NLP, which progressed in parallel to other developments in NLP. After 2019, self-supervised learning with language models became more of a substrate of NLP, as using BERT has become the norm. The acceptance that a single model could be useful for such a wide range of tasks marks the beginning of the era of foundation models.

Foundation models have led to an unprecedented level of homogenization: Almost all state-of-the-art NLP models are now adapted from one of a few foundation models, such as BERT, RoBERTa, BART, T5, etc. While this homogenization produces extremely high leverage (any improvements in the foundation models can lead to immediate benefits across all of NLP), it is also a liability; all AI systems might inherit the same problematic biases of a few foundation models [Bolukbasi et al. 2016; Caliskan et al. 2017; Abid et al. 2021, inter alia]) — see §5.1: fairness, §5.6: ethics for further discussion.

We are also beginning to see a homogenization across research communities. For example, similar Transformer-based sequence modeling approaches are now applied to text [Devlin et al. 2019; Radford et al. 2019; Raffel et al. 2019], images [Dosovitskiy et al. 2020; Chen et al. 2020d], speech [Liu et al. 2020d], tabular data [Yin et al. 2020], protein sequences [Rives et al. 2021], organic molecules [Rothchild et al. 2021], and reinforcement learning [Chen et al. 2021b; Janner et al. 2021]. These examples point to a possible future where we have a unified set of tools for developing foundation models across a wide range of modalities [Tamkin et al. 2021b].

Besides the homogenization of approaches, we also see the homogenization of actual models across research communities in the form of multimodal models — e.g., foundation models trained on language and vision data [Luo et al. 2020; Kim et al. 2021a; Cho et al. 2021; Ramesh et al. 2021; Radford et al. 2021]. Data is naturally multimodal in some domains—e.g., medical images, structured data, clinical text in healthcare (§3.1: healthcare). Thus, multimodal foundation models are a natural way of fusing all the relevant information about a domain, and adapting to tasks that also span multiple modes (Figure 2).

## Links

- Topic: [BERT](/topics/bert.md)
- Topic: [Foundation model](/topics/foundation-model.md)
- Topic: [Homogenization](/topics/homogenization.md)
- Topic: [Multimodality](/topics/multimodality.md)
- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Previous part: [1.1 Emergence and homogenization (part 1)](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md)
- Continues in: [1.1 Emergence and homogenization (part 3)](/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
