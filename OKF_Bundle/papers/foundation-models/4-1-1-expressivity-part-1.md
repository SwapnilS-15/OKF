---
type: Paper Section
title: "4.1.1 Expressivity. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.1 Modeling › 4.1.1 Expressivity. (part 1 of 2), pp. 75–76."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.1 Modeling", "4.1.1 Expressivity."]
pages: [75, 76]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=75"
    title: "On the Opportunities and Risks of Foundation Models, pp. 75–76"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.1 Expressivity. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.1 Modeling › 4.1.1 Expressivity. · pp. 75–76*

[p. 75]

Expressivity concerns with the theoretical and practical capacity of a network to model the data distribution it is trained over and represent it in a flexible manner. Prior works have proposed formal expressivity measures to characterize the complexity of functions a network can compute, or more precisely, approximate, which is essentially affected by its depth, width, connectivity, and structural patterns [Raghu et al. 2017].

As the No Free Lunch theorem suggests, there is no single model or algorithm that suits best for all cases [Wolpert and Macready 1997], and so, for our purposes, we are particularly interested in identifying which models could effectively capture the facets of natural information, such as human language or real-world images [Goodfellow et al. 2016]. These modalities are either continuous (as in vision) or discrete (as in language), are distinctly hierarchical and high-dimensional, and present a complex set of relations and interactions among their constituent elements, whether these are pixels, words or physical objects.

Indeed, recent breakthroughs in generative modeling provide strong evidence for the high expressivity of neural networks, as they successfully express distributions of textual [Brown et al. 2020; Devlin et al. 2019; Lieber et al. 2021; Wang and Komatsuzaki 2021], auditory [van den Oord et al. 2016], and visual [Karras et al. 2020; Brock et al. 2018] domains, and generate samples of high fidelity, diversity and realism.

**Inductive Biases.** Much of the success of neural networks over the last decade in modeling natural data is owed to the networks’ high depths, as could be roughly measured by the number of stacked non-linear layers they are composed of, or the number of computational steps they take during their chain-of-reasoning. Great depths play a crucial role in enhancing networks’ expressivity, allowing them to form powerful hierarchical and distributed representations that could generalize from the training data to new unseen examples [He et al. 2016b; Levine et al. 2020].

The universal approximation theorem [Lu et al. 2019b] indeed states that even simple multilayer perceptrons (MLPs) can represent a broad set of functions, while different inductive biases, as those implemented in Recurrent Neural Networks (RNNs) or Convolutional Neural Networks (CNNs) [Goodfellow et al. 2016], can improve the learning efficiency and enhance the capacity of a given network to model different forms of information: sequential data, common to language, speech and time-series, for the former, or spatially-invariant information, as in images or videos, for the latter.

**Transformer Networks & Attention.** Meanwhile, transformer networks [Vaswani et al. 2017], introduced more recently, demonstrate the importance of capturing long-range dependencies and pairwise or higher-order interactions between elements. They build on the self-attention mechanism [Vaswani et al. 2017; Bahdanau et al. 2014] that enables shorter computation paths and provides direct means to compare elements far-across the input data (such as a pronoun and its antecedent in a sentence, or two sentences that refer to the same topic).

From another perspective, the multiplicative interaction embodied in both attention as well as gating structures (as in LSTMs [Hochreiter and Schmidhuber 1997] or Mixture-of-Experts [Shazeer et al. 2017]) offers a more flexible alternative to the rigid fixed-weight computation of MLPs and CNNs, dynamically adapting the computation to the input at hand. This proves especially useful for language modeling, where, for instance, given a sentence like “She ate the ice-cream with the X", while a feed-forward network would always process it in the very same manner, an attentionbased model could adapt its computation to the input — updating the contextual representation of the word “ate” if the prepositional phrase (PP) attachment X is “spoon”, or instead link it to the “ice-cream" if X refers e.g., to “strawberries" [Zavrel et al. 1997].

[p. 76]

**General-Purpose Computation.** A final notable advantage of attention over prior architectures stems from its stronger generality, where it is not strongly tied to a particular task or domain, as is the case for the local receptive field of convolution or the sequential assumption of recurrent networks, both reflecting inherent properties specific to the vision and language modalities respectively. We hypothesize that the general-purpose nature of attention and transformers contributes to their broad applicability for a wide range of research problems and applications [Liu et al. 2019; Dosovitskiy et al. 2020; Hudson and Zitnick 2021].

## Links

- Topic: [Transformer architecture](/topics/transformer.md)
- Continues in: [4.1.1 Expressivity. (part 2)](/papers/foundation-models/4-1-1-expressivity-part-2.md)
- Parent section: [4.1 Modeling](/papers/foundation-models/4-1-modeling.md)
- Previous section: [4.1 Modeling](/papers/foundation-models/4-1-modeling.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
