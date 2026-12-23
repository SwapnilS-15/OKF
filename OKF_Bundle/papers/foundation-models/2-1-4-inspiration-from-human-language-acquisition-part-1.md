---
type: Paper Section
title: "2.1.4 Inspiration from human language acquisition. (part 1 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.1 Language › 2.1.4 Inspiration from human language acquisition. (part 1 of 2), pp. 25–26."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.1 Language", "2.1.4 Inspiration from human language acquisition."]
pages: [25, 26]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=25"
    title: "On the Opportunities and Risks of Foundation Models, pp. 25–26"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.1.4 Inspiration from human language acquisition. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.1 Language › 2.1.4 Inspiration from human language acquisition. · pp. 25–26*

[p. 25]

Though foundation models have constituted a huge source of progress in creating NLP systems that act more like humans, there are still significant ways in which the linguistic system that they acquire, as well as the learning process, differ from human language. Understanding the implications of this gap between machine and human language learning is a necessary part of developing a research community informed about the linguistic limits and possibilities of foundation models.

Human language acquisition is very efficient: foundation models like GPT-3 are trained on around three to four orders of magnitude more language data than most humans will ever hear or read, and certainly much more than children have been exposed to by the time they are mostly linguistically competent. One salient difference between foundation models and human language acquisition is that human language is grounded to the real world [Saxton 2017]. For example babies and caretakers point to objects during language development [Colonnesi et al. 2010], and babies learn the grounded meanings of words that refer to common objects before they learn a lot of the other aspects of the linguistic system [Bergelson and Swingley 2012]. Most foundation models used in NLP, on the other hand, learn from the distributional information of raw, ungrounded text, and (in contrast to human learners) Zhang et al. [2021] show that RoBERTa models express abstract syntactic features before usable meaning. Powerful ungrounded statistical learning is indeed also present in babies [Saffran et al. 1996], so it is no doubt an important factor in acquisition. Nevertheless, advancing grounded language learning for foundation models remains an important direction for approaching human acquisition efficiency [Dupoux 2018; Tan and Bansal 2020; Zellers et al. 2021a, inter alia] (see §2.2: vision and §2.3: robotics for the multimodal potential of foundation models, and §2.6: philosophy for a discussion of whether foundation models can understand language without grounding). Another important direction is examining the inductive biases in foundation

[p. 26]

Fig. 6. Language Acquisition for humans and foundation models. While there are certainly different inductive biases between the human brain and foundation models, the ways that they learn language are also very different. Most saliently, humans interact with a physical and social world in which they have varied needs and desires, while foundation models mostly observe and model data produced by others.

models and how they relate to the inductive biases in the human mind, both those specific to language learning and those general to human cognition [Linzen and Baroni 2021]. Though the human brain may be more architecturally specialized for efficient language acquisition, foundation models are not blank-slate learners [Baroni 2021], and understanding and aligning these linguistic inductive biases is an important future direction for research in foundation models.

A significant factor in the efficiency of language acquisition is the fact that humans acquire a systematic and generalizable language system. Though there are many differing theories about what types of theoretical abstractions the human language system makes [e.g., Comrie 1989; Chomsky 2014; Croft 2001; Jackendoff 2011], it is generally agreed that humans learn language in a way that allows them to easily slot new knowledge into existing abstractions and productively create new grammatical sentences. For example, a ten-year-old child has acquired a lot of the abstractions about how their language works, though the actual words and constructions that they produce will change drastically over the next ten years. Foundation models, on the other hand, often do not acquire the systematic abstractions that we expect from humans. For example, when a foundation model produces a linguistic construction accurately one time there is no guarantee that future uses of that construction will be mostly consistent, especially after a significant domain shift in the subject matter [examples of work examining limitations of foundation models in systematicity include Lake and Baroni 2018; Kim and Linzen 2020; Bahdanau et al. 2018; Chaabouni et al. 2021]. NLP faces the challenge of developing some sort of systematicity in acquisition for foundation models, without regressing to systems that rely too heavily on rigid linguistic rules.

Language learning continues for a speaker’s whole lifetime: the grammar of human languages evolves, and humans flexibly adapt to novel linguistic situations [Sankoff 2018]. For example, as new terms and concepts arise in an adult’s life, they can use them relatively easily in grammatical

## Links

- Continues in: [2.1.4 Inspiration from human language acquisition. (part 2)](/papers/foundation-models/2-1-4-inspiration-from-human-language-acquisition-part-2.md)
- Parent section: [2 CAPABILITIES](/papers/foundation-models/2-capabilities.md)
- Previous section: [2.1.3 Language variation and multilinguality.](/papers/foundation-models/2-1-3-language-variation-and-multilinguality-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
