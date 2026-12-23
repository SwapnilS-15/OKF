---
type: Paper Section
title: "9 Related work and discussion (part 1 of 2)"
description: "HELM, 9 Related work and discussion (part 1 of 2), pp. 75–76."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["9 Related work and discussion"]
pages: [75, 76]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=75"
    title: "Holistic Evaluation of Language Models, pp. 75–76"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9 Related work and discussion (part 1 of 2)

*Holistic Evaluation of Language Models › 9 Related work and discussion · pp. 75–76*

[p. 75]

**The rise of language models.** Language modeling has a long-standing tradition of study across human language processing and computational language processing (Shannon, 1948; Lounsburg, 1954; Goldman-Eisler, 1958; Baker, 1975b;a; Jelinek, 1976; 1990; Hale, 2001; Levy, 2008; Merity et al., 2018; Radford et al., 2018; Devlin et al., 2019; Brown et al., 2020; Chowdhery et al., 2022). Language modeling has also been seen as a grand challenge for AI, most notably in the Hutter Prize and the associated enwiki8 benchmark on data compression. However, in contrast to these prior framings, where language models were viewed as standalone generative models, the models we study in this work instead are better understood by situating language models in two broader contexts. First, given the models function as adaptable foundations for the myriad scenarios they are tested on, we view language models as foundation models in service of building performant systems for these downstream use cases (Bommasani et al., 2021). Second, as we demonstrate in

76See [https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation\_reiteration](https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation_reiteration) and [https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation\_wedging](https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation_wedging).

77https://en.wikipedia.org/wiki/Hutter\_Prize

[p. 76]

our agnosticity to how the models are constructed, we view language models as natural language interfaces (see Lee et al., Forthcoming).

As Bommasani et al. (2021, §1.1) describe, the rise of language models in NLP initiated the foundation model paradigm. Specifically, ELMo (Peters et al., 2018), GPT (Radford et al., 2018), and BERT (Devlin et al., 2019) demonstrated that pretraining using language modeling objectives could produce powerful general-purpose representations for many downstream use cases, building on prior evidence of the successes of pretraining (Mikolov et al., 2013; Pennington et al., 2014). Further, these works, especially GPT and later GPT-2 (Radford et al., 2019), produced models with qualitatively better generative capabilities than what had been seen previously.

Together, these formative works ushered in significant change in the status of language modeling in NLP: language models rapidly became the substrate for almost all modeling work, especially with the advent of open infrastructure through Hugging Face Transformers (Wolf et al., 2019) and models developed for languages beyond English (e.g. multilingual-BERT, XLM; Devlin et al., 2019; Conneau & Lample, 2019). Since then, we have seen a proliferation of different organizations building language models, often through conceptually similar means, with a rapid growth in scale and resource-intensivity. Notably, some of the models (e.g. TNLG v2 (530B)) we benchmark 1000× larger than ELMo and BERT. These models can cost millions of dollars to train, requiring extensive systems-level optimizations and dedicated large-scale compute (Narayanan et al., 2021). These changes have also translated from research to deployment: language models are directly exposed as commercial APIs or are integrated into ubiquitous products (see Bommasani et al., 2022, §5) as part of an emerging commercial ecosystem (Bommasani et al., 2021, §1.2).

**Benchmarks in NLP.** Similar to language modeling, benchmarking has a long history in NLP. As Karen Spärck Jones put it in her ACL Lifetime Achievement Award speech, “proper evaluation is a complex and challenging business” (Spärck Jones, 2005). To address this challenge, the practice of benchmarking rose to prominence as the core methodology in the 1980’s and, especially, the 1990’s (see Liberman, 2010; Spärck Jones & Galliers, 1995). This transition was well-demonstrated by initiatives such as the Message Understanding Conference (MUC; Grishman & Sundheim, 1996) and the Text Retrieval Conference (TREC; Voorhees & Harman, 1998). And it coincided with a broader shift in the field towards statistical and datadriven methods with large datasets (e.g. the Penn Treebank (Marcus et al., 1999)) and new venues like the Conference on Empirical Methods for Natural Language Processing (EMNLP, 1996).

## Links

- Continues in: [9 Related work and discussion (part 2)](/papers/helm/9-related-work-and-discussion-part-2.md)
- Previous section: [8.5.1 Disinformation](/papers/helm/8-5-1-disinformation-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
