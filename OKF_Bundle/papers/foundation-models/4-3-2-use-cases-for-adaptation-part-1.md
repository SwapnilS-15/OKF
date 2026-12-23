---
type: Paper Section
title: "4.3.2 Use cases for adaptation. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.3 Adaptation › 4.3.2 Use cases for adaptation. (part 1 of 2), pp. 87–88."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.3 Adaptation", "4.3.2 Use cases for adaptation."]
pages: [87, 88]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=87"
    title: "On the Opportunities and Risks of Foundation Models, pp. 87–88"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.2 Use cases for adaptation. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.3 Adaptation › 4.3.2 Use cases for adaptation. · pp. 87–88*

[p. 87]

Adaptation is useful whenever the desired use case of a model differs from the relatively general training objective used for foundation model training (§4.2: training). Most commonly considered is the case in which a foundation model is adapted to perform a specific task (e.g., text summarization or animal classification from images), narrowing the scope of the model. Indeed, the vast majority of existing approaches described earlier in this section have targeted this setting. However, other forms of adaptation are useful, such as making local model edits to correct undesirable predictions for particular inputs or adding privacy constraints to the trained foundation model, which are task-agnostic. In this subsection, we describe a variety of use cases for adaptation, the methods that are most applicable to them, and remaining challenges in addressing these settings.

**Task specialization.** The most widely-studied case of foundation model adaptation is that of task specialization, in which a foundation model is adapted to optimize performance for a specific task or set of tasks. For example, specializing for summarization tasks would induce foundation model behavior to extract key ideas from the input document(s) and re-organize them in short summary sentences. Various adaptation procedures have proven effective for task specialization, showing significant improvement over performance of the unadapted model [Howard and Ruder 2018; Brown et al. 2020]. In addition to the relatively widely-studied setting of specializing foundation models to specific tasks, other task-agnostic adaptation problems become increasingly challenging (but no less important) for foundation models owing to their size and computational demands. For example, the cost of training foundation models makes continual training over time to keep a model’s predictions up to date with current events particularly expensive. Additionally, the challenge of collecting massive anonymized datasets used to train foundation models (§4.6: data) make the likelihood of personal information leakage into training sets non-trivial; mechanisms to efficiently remove training data from a foundation model post-facto are therefore desirable.

58Assuming the foundation model provider enables the input space to be continuous.

[p. 88]

**Temporal adaptation.** Ideally, foundation models store knowledge that closely represents the state of the world, independent of modality. However, the world is constantly changing; new heads of state are elected, clothing styles change, social norms and beliefs shift (§5.6: ethics), and the use of language evolves, causing a shift in the input distribution, target predictive distribution, or both. This temporal shift presents a challenging statistical problem due to the induced distribution shift, as discussed in §4.8: robustness. For foundation models, temporal shift also presents a particularly difficult computational problem; due to the computationally demanding nature of training foundation models [Shoeybi et al. 2019; Brown et al. 2020], frequent re-training from scratch might carry unacceptable financial or environmental impacts [Bender et al. 2021] (§5.3: environment), or simply take too long to be a viable method for keeping models up to date. In visual domains, gradual self-training on unlabeled data across intermediate time points can bridge the temporal shift across a long time period, but remains an expensive retraining procedure [Kumar et al. 2020a].

In the context of language models, temporally-partitioned diagnostic datasets help quantify the rate at which large language models become outdated [Lazaridou et al. 2021; Hombaiah et al. 2021; Dhingra et al. 2021], showing that classic techniques like re-weighting training data and dynamic evaluation (updating model parameters with new data at production time [Mikolov et al. 2010]) can partially alleviate, but not fully solve, this problem. Explicitly conditioning a language model on the time period it is intended to model is another technique that has shown some promise [Dhingra et al. 2021]. An alternative strategy to addressing temporal shift is to design retrievalbased (semi-parametric) models, which augment the model input with additional context retrieved from a large, human-interpretable database (e.g., Wikipedia articles) [Karpukhin et al. 2020; Lewis et al. 2020b; Guu et al. 2020; Khandelwal et al. 2020; Khattab et al. 2020]. For retrieval-based models, adaptation corresponds to updating individual units of information in the database (e.g., single paragraphs of encyclopedia articles) without re-training the model. While promising, challenges for retrieval-based approaches remain both in training an accurate retrieval mechanism and in accurately conditioning on the retrieved information [Lewis et al. 2020b]. We revisit the problem of temporal adaptation in the more general context of continual learning later in the section.

## Links

- Topic: [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- Topic: [Privacy and security](/topics/privacy.md)
- Continues in: [4.3.2 Use cases for adaptation. (part 2)](/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-2.md)
- Parent section: [4.3 Adaptation](/papers/foundation-models/4-3-adaptation.md)
- Previous section: [4.3.1 Methods for foundation model adaptation.](/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
