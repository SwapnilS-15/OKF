---
type: Paper Section
title: "1.4.3 Overview of technology. (part 2 of 3)"
description: "Foundation Models report, 1 INTRODUCTION › 1.4 Overview of this report › 1.4.3 Overview of technology. (part 2 of 3), pp. 17–18."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.4 Overview of this report", "1.4.3 Overview of technology."]
pages: [17, 18]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=17"
    title: "On the Opportunities and Risks of Foundation Models, pp. 17–18"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.4.3 Overview of technology. (part 2 of 3)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.4 Overview of this report › 1.4.3 Overview of technology. · pp. 17–18*

[p. 17]

**§4.5: Systems.** While the training data (§4.6: data) determines the theoretical information available for foundation models, and model architectures (§4.1: modeling) and training objectives (§4.2: training) determine how much of this information can be extracted, computer systems determine what is practically achievable. Systems are a key bottleneck for scaling in terms of data and model size, both of which appear to reliably track with improvements in capabilities. To ensure that we can train the next generation of foundation models efficiently (with respect to time and cost), we will require the co-design of algorithms, models, software, and hardware. This co-design is already starting to happen to in various forms, from carefully tuned parallelism strategies to new architectures such as retrieval-based and mixture-of-expert models. Beyond training, we consider what will be required to deploy applications on top of foundation models (e.g., efficient inference).

[p. 18]

**§4.6: Data.** Data is the lifeblood of foundation models; the training data of these models largely determines what these capabilities these models can acquire. The centrality of data is not unique to foundation models; recent calls for data-centric AI [Press 2021; Ré 2021] indicate the pervasive importance of managing, understanding, and documenting data used to train machine learning models. For foundation models specifically, the current modus operandi is for training data to be selected using unspecified or unclear principles with a general lack of transparency regarding the nature of training data. We believe an alternative approach is needed to re-imagine the data ecosystem surrounding foundation models: we draw upon work on data visualization and management to propose a data hub for foundation models. We articulate how this proposal relates to many of the relevant data-centric considerations for foundation models: selection, curation, documentation, access, visualization and inspection, quality assessment, and legal regulation.

**§4.7: Security and privacy.** Security and privacy for foundation models is largely uncharted at present. Fundamentally, foundation models are a high-leverage single point of failure, making them a prime target for attack: existing work demonstrates a variety of security vulnerabilities (e.g., adversarial triggers to generate undesirable outputs) or privacy risks (e.g., memorization of training data) for these models. Further, the generality of foundation models compounds these concerns, intensifying the risk for function creep or dual use (i.e., use for unintended purposes). For security, we view foundation models as akin to operating systems in traditional software systems; we discuss steps towards secure foundation models which, if achieved, would provide a strong abstraction layer to build upon for reliable ML applications. For privacy, by leveraging knowledge transfer from public data, foundation models may enable more sample efficient adaptation to sensitive data distributions, i.e., privacy-preserving applications may incur less degradation in accuracy when built using foundation models.

**§4.8: Robustness to distribution shifts.** A major limitation of standard machine learning is that it produces models that are not robust to distribution shifts, where the training distribution does not match the test distribution (for the downstream task). Existing work shows that adapting a foundation model trained on a broad range of unlabeled data improves the robustness of adapted models across a wide variety of shifts. This opens a new set of promising directions for improving training and adaptation of foundation models for robustness. However, we do not believe that foundation models are a panacea for robustness — challenges such as extrapolation across time and spurious correlations are not likely to be fully addressed.

**§4.9: AI safety and alignment.** Ensuring foundation models are reliable (§4.5: systems), robust (§4.8: robustness), and interpretable (§4.11: interpretability) is increasingly important when considering the potential real-world applications of these models. In addition to critical and immediate considerations, we also consider the relationship between foundation models and larger-scale risks, hazards, and harms that have the potential for increased relevance as model capabilities continue to advance. For example, we consider the importance of aligning foundation models such that they are not deployed with misspecified goals or values. We also discuss the relevance of forecasting the emergent behaviors of foundation models (e.g., the ability to deceive or plan strategically), which may complicate attempts to adapt them to particular tasks, and may require new approaches for interpretability (§4.11: interpretability) or evaluation (§4.4: evaluation).

## Links

- Previous part: [1.4.3 Overview of technology. (part 1)](/papers/foundation-models/1-4-3-overview-of-technology-part-1.md)
- Continues in: [1.4.3 Overview of technology. (part 3)](/papers/foundation-models/1-4-3-overview-of-technology-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
