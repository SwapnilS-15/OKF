---
type: Paper Section
title: "4.1.3 Multimodality."
description: "Foundation Models report, 4 TECHNOLOGY › 4.1 Modeling › 4.1.3 Multimodality., pp. 77–78."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.1 Modeling", "4.1.3 Multimodality."]
pages: [77, 78]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=77"
    title: "On the Opportunities and Risks of Foundation Models, pp. 77–78"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.3 Multimodality.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.1 Modeling › 4.1.3 Multimodality. · pp. 77–78*

[p. 77]

Traditionally, the fields of computer vision, robotics, and NLP have made progress in an independent manner, with separate communities developing specific approaches suitable for each modality. A conducive consequence the rise of deep learning has brought about was the bridges it helped forming among the various communities and research areas within AI, as seemingly different problems could now be tackled by closely-related approaches, and studies of originally remote topics began converging to a common ground. This breakthrough opened up a new range of possibilities, fostering pioneering exploration into the theme of multimodality, encompassing areas as varied as language grounding [Lynch and Sermanet 2020], visual semantics [Conser et al. 2019], embodied environments [Savva et al. 2019a] and interactive agents [Gray et al. 2019].

Essentially, multimodality serves as a key component of intelligence, and is a crucial factor for the development of both thorough and broad comprehension of the world. Concretely, language learning is more effective when occurring in a grounded environment rather than in a vacuum. And inversely, from the vision perspective, language encourages the emergence of abstractions that link between low-level perceptual signals and statistics to semantic concepts of objects, properties, agents and motivations, thereby enriching and elevating visual representations.

In light of these observations, we argue that foundation models should ideally connect together the different modalities, distill their embodied information into a shared multifaceted representation, and capture the full range of inter-connections and relations among them so as to furnish a wide range of capabilities (see §2.1: language, §2.2: vision,§2.3: robotics, §2.4: reasoning).

**Generality and Specialization.** An important design choice for multimodal foundation models is the degree of specialization, or the structural sharing between the modules responsible for each modality. Naturally, data of different domains exhibits diverse kinds of structures and properties — where, for instance, language is discrete while vision is continuous. At first sight, this variation hints that specialized inductive biases tailored for each modality could be of aid. Yet, as training scales

[p. 78]

upwards and models are provided with the opportunity to base their learning less on structural priors and more on the data itself, general approaches that maintain only a handful of broad general assumptions prove in fact a lot more successful than task-specific alternatives. And so, as corroborated by recent success of general-purpose models like transformers across different modalities — both linguistic [Liu et al. 2019; Lan et al. 2019] and visual [Dosovitskiy et al. 2020; Hudson and Zitnick 2021], we see that generality is critical for improving AI capabilities.

**Multimodal Interactions.** Another key consideration for multimodal models relates to weight sharing: do the various modalities benefit from using the same or different parameters for their respective components? Prior works have shown that fruitful transfer could certainly occur across modalities, but the ideal degree of sharing remains unclear, so is the existence of principled ways for discovering it.

Finally, a major design question concerns with the forms of the multimodal interactions supported by the model, which vary widely between concrete cases and examples: Cross-modal or late-fusion models such as ConVIRT [Zhang et al. 2020a] and CLIP [Radford et al. 2021] maintain fully separate encoders for each data source, and compare their spaces only at the ultimate computation stage, using e.g., a simple dot product. Meanwhile, early-fusion models, such as ViLBERT [Lu et al. 2019a; Cho et al. 2021], jointly reason over multiple modalities necessary for tasks of visual reasoning and question answering. Identifying the optimal stage and form for merging the respective vector spaces [Nagrani et al. 2021] remains an open research question.

Overall, while there seems to be a consensus within the community about the importance of multimodality, models that go beyond shallow alignment of vision and language are yet to exist, and the theme of grounded language learning in embodied environments still has much room for exploration.

## Links

- Topic: [Multimodality](/topics/multimodality.md)
- Parent section: [4.1 Modeling](/papers/foundation-models/4-1-modeling.md)
- Previous section: [4.1.2 Scalability.](/papers/foundation-models/4-1-2-scalability.md)
- Next section: [4.1.4 Memory.](/papers/foundation-models/4-1-4-memory.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
