---
type: Paper Section
title: "2.4.2 What’s the role of foundation models?"
description: "Foundation Models report, 2 CAPABILITIES › 2.4 Reasoning and search › 2.4.2 What’s the role of foundation models?, pp. 42–43."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.4 Reasoning and search", "2.4.2 What’s the role of foundation models?"]
pages: [42, 43]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=42"
    title: "On the Opportunities and Risks of Foundation Models, pp. 42–43"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.4.2 What’s the role of foundation models?

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.4 Reasoning and search › 2.4.2 What’s the role of foundation models? · pp. 42–43*

[p. 42]

**Generativity.** We believe that the generative capabilities of foundation models are essential for effective reasoning. Due to the unbounded search space, it becomes intractable to enumerate all kinds of possibilities. Instead, with foundation models, one can model the distribution of the optimal decisions, and generate suitable candidates to proceed to the next step. In particular, as foundation models offer a generic way of modeling the output space as a sequence, the next decision generation is entirely unconstrained and hence universal. Such flexibility is essential for many of the reasoning challenges we discussed, to allow creative generation in domains such as mathematical conjecturing [Li et al. 2021b] and synthesizing novel programs [Chen et al. 2021f]. As one scales up foundation models, the capabilities of capturing such statistical structures also grow immensely [Polu and Sutskever 2020].

**Universality.** As we mentioned in the last section, many reasoning problems exhibit similar latent structures. We believe that the unifying framework imposed by a foundation model can transfer and share significant heuristics across tasks, ranging from generalizing low-level techniques that work well for one task to new scenarios all the way to directly finding meta-techniques that work well across numerous kinds of problems. In addition, since a foundation model is trained across many domains, it can positively transfer meta-knowledge encoded in the foundation models’ weights across tasks and domains [Papadimitriou and Jurafsky 2020; Wu et al. 2021f; Lu et al. 2021a]. The foundation model training and adaptation framework encourage a separation of concerns, where foundation model training learns meta-knowledge such as the shared search tree structure between drug retrosynthesis and propositional logic proofs, and the adaptation phase can focus on learning the task specific vocabulary. Thus, foundation models can reduce the complexity of the learning problem in the adaptation phase, improving sample complexity and generalization.

**Grounding.** Reasoning problems are often easily expressed in symbolic languages (e.g., mathematics, code, SMILE representation of molecules). However, these symbols have deep underlying semantic meanings — saying “isosceles triangle” paints a vivid image in the human mind. Foundation models can enable deep groundings and semantic meanings. First, grounding representations in other modalities, such as visual or physical, are essential to grasp abstract concepts in reasoning tasks and endow them with concrete meaning [Larkin and Simon 1987; Jamnik 2001]. Since the models may be trained on multiple modalities, foundation models can assist in understanding a range of data sources (e.g., images, texts). Hence, in the geometry example case, with its understanding of geometrical shapes learned in natural images, a foundation model could effectively utilize the diagrammatic representation of the problem. However, aligned multi-modal data in reasoning is scarce, and it remains an open question whether foundation models can discover connections between different modalities in an unsupervised manner (e.g., discovering of commutative diagram with the corresponding algebraic equations). Furthermore, even within the symbolic domain, symbols can have various levels of interpretation. For example, high-level programming languages can be translated to low-level assembly codes. Foundation models can learn a shared representation that encompasses these various views. Past works have shown that self-supervised tasks [Han et al.

[p. 43]

2021; Peng et al. 2021; Li et al. 2021a] allow the model to understand the inner workings behind the high-level code scripts, and further assist downstream tasks.

## Links

- Parent section: [2.4 Reasoning and search](/papers/foundation-models/2-4-reasoning-and-search.md)
- Previous section: [2.4.1 What are the current tasks?](/papers/foundation-models/2-4-1-what-are-the-current-tasks.md)
- Next section: [2.4.3 Future challenges in reasoning.](/papers/foundation-models/2-4-3-future-challenges-in-reasoning.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
