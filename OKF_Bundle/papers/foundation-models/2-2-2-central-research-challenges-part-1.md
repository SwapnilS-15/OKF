---
type: Paper Section
title: "2.2.2 Central research challenges. (part 1 of 3)"
description: "Foundation Models report, 2 CAPABILITIES › 2.2 Vision › 2.2.2 Central research challenges. (part 1 of 3), pp. 31–32."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.2 Vision", "2.2.2 Central research challenges."]
pages: [31, 32]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=31"
    title: "On the Opportunities and Risks of Foundation Models, pp. 31–32"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2.2 Central research challenges. (part 1 of 3)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.2 Vision › 2.2.2 Central research challenges. · pp. 31–32*

[p. 31]

Our discussion of research challenges is motivated by the downstream application domains where foundation models may further the integration and impact of vision models. We highlight a few such areas: (1) ambient intelligence for healthcare and home environments: building upon existing approaches for ambient intelligence in these settings [Haque et al. 2017; Lyytinen and Yoo 2002; Hong and Landay 2004], foundation models may offer the potential for better detection of finegrained human activities and medical events, as well as improved assistive interaction for clinicians, patients, and everyday consumers (see also §3.1: healthcare). (2) mobile and consumer applications: foundation models with stronger multimodal grounding may enable more capable interactivity of services in mobile settings, and fundamental improvements in generation capability from vision and language inputs can benefit computational photography and content editing applications [Delbracio et al. 2021; Ramesh et al. 2021; Park et al. 2019] (see also §2.5: interaction). (3) embodied, interactive agents: perception models have already proven effective as both inputs [Sermanet et al. 2018] and reward functions [Chen et al. 2021c; Shao et al. 2020] in robotics settings; foundation models trained on large collections of egocentric (real/simulated, human/robotic) visual data [Damen et al. 2018; Chen et al. 2021e] may potentially further this progress by capturing a wider distribution of visual scenes, objects, and actions (see also §2.3: robotics).

The extent to which foundation models may further impact these application settings hinges on the degree to which the capabilities outlined in §2.2.1: vision-capabilities are realized. To bridge the significant gaps between present, short-term, and long-term anticipated capabilities, we must address current limitations of foundation models for vision, including their training and evaluation. Below, a subset of corresponding key challenges:

**Semantic systematicity and perceptual robustness.** Humans have a remarkable capacity for generalizing visual understanding to unseen compositions, and reasoning about the physical and geometric properties of novel objects and scenes [Lake et al. 2015]. While current foundation models have shown promising capability for image synthesis and early results for generalization to fine-grained language inputs, these models still struggle to generalize to compositions of simple shapes and colors [Ramesh et al. 2021; Radford et al. 2021; Rong 2021]. Generalizability goes beyond semantics as well; visual scenes and objects have a natural regularity to their physical dynamics and geometric properties. Foundation models have shown early indications of understanding scene and object geometry [Ramesh et al. 2021]. Further, early efforts towards physical scene and

[p. 32]

geometric understanding in perception models may provide guidance for ongoing foundation model development [Yi et al. 2019; Bakhtin et al. 2019; Li et al. 2020b]. Indeed, the continued incorporation of multiple modalities (e.g., audio) in foundation models may prove beneficial towards these aims [Zhang et al. 2017; Gao et al. 2020b; Jaegle et al. 2021a]. However, the specific techniques to enable generalizing the initial observed capabilities robustly to a wide range of natural scenes and objects at the level of humans remains an open research challenge for foundation models.

## Links

- Continues in: [2.2.2 Central research challenges. (part 2)](/papers/foundation-models/2-2-2-central-research-challenges-part-2.md)
- Parent section: [2.2 Vision](/papers/foundation-models/2-2-vision-part-1.md)
- Previous section: [2.2.1 Key capabilities and approaches.](/papers/foundation-models/2-2-1-key-capabilities-and-approaches-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
