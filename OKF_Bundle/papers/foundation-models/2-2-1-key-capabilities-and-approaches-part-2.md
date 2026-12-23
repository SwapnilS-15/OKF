---
type: Paper Section
title: "2.2.1 Key capabilities and approaches. (part 2 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.2 Vision › 2.2.1 Key capabilities and approaches. (part 2 of 2), pp. 30–31."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.2 Vision", "2.2.1 Key capabilities and approaches."]
pages: [30, 31]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=30"
    title: "On the Opportunities and Risks of Foundation Models, pp. 30–31"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2.1 Key capabilities and approaches. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.2 Vision › 2.2.1 Key capabilities and approaches. · pp. 30–31*

[p. 30]

With foundation models, the development of such self-supervision techniques has enabled training at greater scales of visual data [Changpinyo et al. 2021], both in terms of its scope as well as its potential diversity. Accordingly, we have seen early indicators of progress on traditional vision tasks in terms of both standard accuracy metrics and few-shot generalization. For image classification and object detection, self-supervised techniques have reported competitive performance to prior fully-supervised approaches [He et al. 2019; Chen et al. 2020c; Radford et al. 2021; Hénaff et al. 2021], without explicit annotations during training and greater sample efficiency during adaptation. For visual synthesis, notable examples include DALL-E [Ramesh et al. 2021] and CLIP-guided generation [Radford et al. 2021; Galatolo et al. 2021], where researchers leverage multimodal language and vision input to render compelling visual scenes. In the short-term, we anticipate that the capabilities of these foundation models will continue to improve along these directions, as training objectives are refined [Chen et al. 2020a; Hénaff et al. 2021; Selvaraju et al. 2021] and architectures are designed to incorporate additional modalities [Jaegle et al. 2021b].

Notably, current foundation models for computer vision are nascent relative to their NLP counterparts (§2.1: language): promising early efforts are still largely centered on RGB image inputs and a subset of core traditional vision tasks. However, the field continues to progress on broader challenges centered on embodied and interactive perception settings (critical for foundation models for robotics [Bohg et al. 2017, §2.3: robotics]). We note a subset of these higher-order goals in Figure 7, including physical scene understanding, reasoning over visual commonsense and temporal

[p. 31]

events, and perception for social affordances. Each of these have been goals for fully-supervised systems, but have proven challenging in part due to the difficulty of annotating these tasks at scale. For instance, standard systems for visual-question answering struggle to answer questions that require commonsense understanding, since these questions often require external knowledge beyond what is present in the pixels alone [Zellers et al. 2019a]. Perceiving human gaze and social affordances in a robust manner remain ongoing challenges for embodied vision systems in interactive agents [Martin-Martin et al. 2021]. By reducing the dependence on explicit annotations, foundation models may enable further progress towards these goals than was previously feasible. Related progress in language foundation models (§2.1: language), which have been able to capture a degree of commonsense over language events [Brown et al. 2020], also suggests a potential avenue towards achieving similar capability over multimodal visual inputs. While the exact roadmap for how to achieve these capabilities in foundation models remains an open problem, a combination of new efficient and flexible architectures (§4.1: modeling), large-scale training (§4.5: systems), self-supervision techniques (§4.2: training) and few-shot adaptation schemes (§4.3: adaptation) may open the door towards capabilities that have been difficult to reach so far.

## Links

- Previous part: [2.2.1 Key capabilities and approaches. (part 1)](/papers/foundation-models/2-2-1-key-capabilities-and-approaches-part-1.md)
- Next section: [2.2.2 Central research challenges.](/papers/foundation-models/2-2-2-central-research-challenges-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
