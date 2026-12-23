---
type: Paper Section
title: "4.4.2 Intrinsic evaluation. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.4 Evaluation › 4.4.2 Intrinsic evaluation. (part 2 of 2), pp. 93–94."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.4 Evaluation", "4.4.2 Intrinsic evaluation."]
pages: [93, 94]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=93"
    title: "On the Opportunities and Risks of Foundation Models, pp. 93–94"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.4.2 Intrinsic evaluation. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.4 Evaluation › 4.4.2 Intrinsic evaluation. · pp. 93–94*

[p. 93]

articulating the presence and intensity of capabilities, skills, and biases identifies concrete areas for improvement (progress), elucidates the current potential (understanding), and expresses relevant aspects efficiently (documentation). Such an approach also is in service of broadly comprehensible evaluation, i.e., evaluation that can be understood by both technical experts, non-technical experts (e.g., policymakers or social scientists) and the general purpose. For example, characterizing the persuasive or rhetorical capabilities of these models may especially intuitive for internalizing their potential for disinformation and misuse (§5.2: misuse) [Buchanan et al. 2021].

Direct evaluation of properties also serves as an important pathway towards better handling of the emergent properties of foundation models; to demonstrate this, we take in-context learning as a case study. In particular, Brown et al. [2020] not only demonstrated GPT-3’s signature capability of robust in-context learning, but also were the first to specifically identify in-context learning as a specific way to adapt and interact with models (through their exploration of GPT-3). Traditional task-based extrinsic evaluation does not provide a clear means by which in-context learning could have been identified; directly interacting with the foundation model appears to be necessary in this case. More generally, while it appears inevitable that many unanticipated phenomena like in-context learning will be recognized through the unstructured or loosely structured exploration of these models and their capabilities, we believe new approaches to evaluation should be sought out that structure this exploration or, more ambitiously, suggest new properties that can then be more rigorously tested for. Intrinsic evaluation may also lower the threshold for demonstrating the potential of foundation models; new approaches for foundation models may be sufficiently promising if they demonstrate improvements in intrinsic evaluation, even if they are not immediately accompanied by corresponding well-suited adaptation methods for eliciting these capabilities in extrinsic evaluation.

There is a significant open question of how intrinsic evaluation should be implemented; the mechanics of such evaluation are unclear. We enumerate a few general principles and considerations that may help inform the design and execution of intrinsic evaluation.

(1) Inspiration from evaluation of humans. Many of the relevant properties, capabilities, and biases we are interested in for foundation models are also of interest for humans, which suggests that methods for measuring these properties in humans may prove to be instructive, or even directly translatable, for evaluating foundation models. For example, psycholinguistic measures of human linguistic competencies can be modified to evaluate foundation model linguistic competencies [Levy 2008; Frank et al. 2013; Linzen et al. 2016; Ettinger and Linzen 2016; Marvin and Linzen 2018; van Schijndel and Linzen 2018; Futrell et al. 2019; Prasad et al. 2019; Ettinger 2020] or psychological measures of human social biases can be modified to evaluate foundation model social biases [Greenwald et al. 1998; Caliskan et al. 2017; May et al. 2019; Guo and Caliskan 2021].

(2) Human-in-the-loop evaluation. Human-in-the-loop evaluation may prove to be critical to provide a more exploratory means for understanding foundation models, including assessing their generative or interactive capabilities. In particular, human interaction with foundation models directly may better identify their emergent capabilities and limitations and direct auditing of foundation models [e.g., Raji and Buolamwini 2019, §5.6: ethics] may advances goals for documentation and transparency.

(3) Validity of intrinsic measures. While intrinsic measures allow for direct measurement at the source, i.e., measurement and evaluation of the properties of a foundation model independent of adaptation and specific tasks, they pose challenges for building trust in the validity [Messick 1987, 1988] of the evaluation. In particular, extrinsic evaluation outcomes may also be important in validating intrinsic measure design, e.g., the predictive validity of intrinsic

[p. 94]

measures (i.e., their ability to (statistically) predicted related downstream outcomes) may prove to be a central criterion.

## Links

- Previous part: [4.4.2 Intrinsic evaluation. (part 1)](/papers/foundation-models/4-4-2-intrinsic-evaluation-part-1.md)
- Next section: [4.4.3 Extrinsic evaluation and adaptation.](/papers/foundation-models/4-4-3-extrinsic-evaluation-and-adaptation.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
