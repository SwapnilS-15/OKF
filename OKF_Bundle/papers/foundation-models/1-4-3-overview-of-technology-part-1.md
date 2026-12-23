---
type: Paper Section
title: "1.4.3 Overview of technology. (part 1 of 3)"
description: "Foundation Models report, 1 INTRODUCTION › 1.4 Overview of this report › 1.4.3 Overview of technology. (part 1 of 3), pp. 16–17."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.4 Overview of this report", "1.4.3 Overview of technology."]
pages: [16, 17]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=16"
    title: "On the Opportunities and Risks of Foundation Models, pp. 16–17"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.4.3 Overview of technology. (part 1 of 3)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.4 Overview of this report › 1.4.3 Overview of technology. · pp. 16–17*

[p. 16]

Now we discuss the technology behind building better model architectures, training and adaptation procedures, and of course scaling up the systems. One crucial but often overlooked topic is data — where does it come from and what is its composition? In addition, we want foundation models to be robust to distribution shifts and secure against attackers. Finally, we wish to understand why foundation models work from both a mathematical perspective as well as an empirical perspective.

**§4.1: Modeling.** What structural properties give rise to a foundation model? In the modeling section, we explore the underlying architectures behind foundation models and identify 5 key attributes. First, we start by discussing expressivity of the computational model — to capture and assimilate real-world information, and scalability — to adeptly handle large quantities of highdimensional data. These properties are successfully realized by existing architectures such as the transformer network [Vaswani et al. 2017] that underpins most foundation models to date. We then proceed to attributes may be essential for the next generation of models, including: multimodallity — to consume, process and potentially produce content from different sources and domains, memory capacity — to effectively store and retrieve the acquired knowledge, and finally, compositionality, to foster successful generalization to novel settings and environments. We believe that realizing the

[p. 17]

full potential envisioned for foundation models will hinge on modelling advances to fulfill these desiderata.

**§4.2: Training.** Training objectives mathematically specify how models should learn and acquire capabilities from their training data. The current status quo for training foundation models involves modality-specific objectives (e.g., masked language modeling [Devlin et al. 2019] for text and SimCLR [Chen et al. 2020c] for images) that are often chosen heuristically. We envision that future training objectives for foundation models will reflect two changes: principled selection derived from systematic evidence and evaluation (§4.4: evaluation), and domain-generality to provide rich, scalable, and unified training signal across data sources and modalities. We also discuss important design trade-offs, including generative vs discriminative training, the choice of input data representation, and the potential of future training objectives that involve explicit representations of goals.

**§4.3: Adaptation.** Foundation models are intermediary assets; they are unfinished and generally should not be used directly, instead requiring adaptation for specific downstream tasks. The de facto approach for adaptation has been fine-tuning, with recent work suggesting that lightweight fine-tuning alternatives and prompting-based methods may achieve favorable accuracy-efficiency tradeoffs. Moving forward, we envision a more expansive view of adaptation that goes beyond just specializing foundation models to perform the task of interest: adaptation will alleviate deficiencies of stand-alone foundation models (e.g., temporal adaptation to reflect changes over time in the world) or introduce constraints (e.g., GDPR compliance relating to the right to be forgotten; §4.7: security); this broader perspective on adaptation coincides with a need for new evaluation protocols (§4.4: evaluation) that systematically evaluate adaptation methods while controlling for resources (e.g., runtime, memory) and access requirements involved in adaptation.

**§4.4: Evaluation.** Evaluation offers context to foundation models by providing a means to track progress, understand models, and document their capabilities and biases. Foundation models challenge the ability of standard evaluation paradigms in machine learning to achieve these goals since they are one step removed from specific tasks. To envision new paradigms in evaluation that suit foundation models, we discuss (a) evaluating foundation models directly to measure their inherent capabilities and inform how foundation models are trained, (b) evaluating task-specific models by controlling for adaptation resources and access, and (c) broader evaluation design to provide richer context beyond measures of accuracy (e.g., robustness (§4.8: robustness), fairness (§5.1: fairness), efficiency (§4.5: systems), environmental impact (§5.3: environment)). Reform of evaluation practices will allow for evaluation that adequately serves both the diverse goals and stakeholders involved in the foundation model paradigm.

## Links

- Continues in: [1.4.3 Overview of technology. (part 2)](/papers/foundation-models/1-4-3-overview-of-technology-part-2.md)
- Parent section: [1.4 Overview of this report](/papers/foundation-models/1-4-overview-of-this-report.md)
- Previous section: [1.4.2 Overview of applications.](/papers/foundation-models/1-4-2-overview-of-applications.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
