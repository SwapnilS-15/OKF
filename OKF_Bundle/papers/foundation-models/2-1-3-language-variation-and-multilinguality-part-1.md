---
type: Paper Section
title: "2.1.3 Language variation and multilinguality. (part 1 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.1 Language › 2.1.3 Language variation and multilinguality. (part 1 of 2), pp. 24–25."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.1 Language", "2.1.3 Language variation and multilinguality."]
pages: [24, 25]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=24"
    title: "On the Opportunities and Risks of Foundation Models, pp. 24–25"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.1.3 Language variation and multilinguality. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.1 Language › 2.1.3 Language variation and multilinguality. · pp. 24–25*

[p. 24]

Though foundation models are surprisingly versatile with the linguistic knowledge they obtain from pretraining, there are limits to this adaptability: it is not clear how successful current foundation models are at handling language variation. Language varies greatly. Apart from the fact that there are thousands of different languages in the world, language varies even within one language or within one speaker. To point out a few examples, informal conversation manifests differently from written language, the grammatical constructions that people reach for when speaking to friends are very different from those used when speaking to someone with authority, and communities of speakers within a language use different dialects. Social and political factors are embedded in how language variation is viewed and valued, and in how much different varieties are represented in NLP research (see for example Blodgett and O’Connor [2017] on the failures of NLP for African American English, and §5.1: fairness for a deeper discussion on inequities in foundation models). Due to their large capacity for learning linguistic information and flexibly adapting that knowledge, foundation models hold promise for expanding NLP to encompass more linguistic diversity. It remains an open research question to understand whether it is possible to make foundation models that robustly and equitably represent language with both its major and subtle variations, giving equal weight and acuity to what makes each linguistic variety distinct [research posing and addressing this question includes Ponti et al. 2019; Bender 2011; Joshi et al. 2020].

Following the success of foundation models for English, multilingual foundation models have been released to extend that success to non-English languages. For most of the over 6,000 languages in the world, the text data available is not enough to train a large-scale foundation model. To give one example, there are over 65 million speakers of Fula, a West African language, but few if any resources available for NLP in Fula [Nguer et al. 2020]. Multilingual foundation models address this by jointly training on multiple languages simultaneously. The multilingual foundation models to date (mBERT, mT5, XLM-R) are each trained on around 100 languages [Devlin et al. 2019; Goyal et al. 2021; Xue et al. 2020]. Joint multilingual training relies on the reasonable assumption that the shared structures and patterns between languages can lead to sharing and transfer from the high-resource languages to the low-resource ones, making foundation models possible for languages where we could not train a stand-alone model. Experiments using and analyzing multilingual foundation models have shown that there is indeed a surprising amount of transfer between and parallel encoding of the different languages in multilingual foundation models [Wu and Dredze 2019; Choenni and Shutova 2020; Pires et al. 2019; Libovicky et al. 2019; Chi et al. 2020; Papadimitriou \`

et al. 2021; Cao et al. 2019].

However, the extent to which these models are robustly multilingual is still an open question. It remains unclear how much models trained on this data can represent aspects of languages that are drastically different from English or for which few language resources are available [Wu and Dredze

[p. 25]

2020], and whether their apparent multilingual performance relies more on assimilation [Lauscher et al. 2020; Virtanen et al. 2019; Artetxe et al. 2020]. Multilingual models show better performance in languages that are similar to the highest-resource languages in their training data, and it has been shown that languages in multilingual models compete for model parameters, making it unclear how much variation can fit in a single model [Wang et al. 2020d]. A salient issue stems from the data that we use to train multilingual foundation models: in many multilingual corpora, English data is not only orders of magnitude more abundant than that of lower-resource languages, but it is often cleaner, broader, and contains examples showcasing more linguistic depth and complexity [Caswell et al. 2021] (see Nekoto et al. [2020] on building participatory and robust multilingual datasets). However, the answer does not simply lie in creating more balanced corpora: there are so many axes of language variation that it would be infeasible to create a corpus that is balanced and representative in all regards. The future, versatility, and equity of foundation models all depend on robustly handling language variation despite unbalanced data [e.g., Oren et al. 2019].

## Links

- Continues in: [2.1.3 Language variation and multilinguality. (part 2)](/papers/foundation-models/2-1-3-language-variation-and-multilinguality-part-2.md)
- Parent section: [2 CAPABILITIES](/papers/foundation-models/2-capabilities.md)
- Previous section: [2.1.2 Impact of foundation models on NLP.](/papers/foundation-models/2-1-2-impact-of-foundation-models-on-nlp-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
