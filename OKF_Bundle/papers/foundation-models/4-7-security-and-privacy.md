---
type: Paper Section
title: "4.7 Security and privacy"
description: "Foundation Models report, 4 TECHNOLOGY › 4.7 Security and privacy, p. 105."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.7 Security and privacy"]
pages: [105, 105]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=105"
    title: "On the Opportunities and Risks of Foundation Models, p. 105"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.7 Security and privacy

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.7 Security and privacy · p. 105*

[p. 105]

Authors: Florian Tramèr\*, Rohith Kuditipudi\*, Xuechen Li\*

Fig. 20. Risks and opportunities raised by foundation models for security and privacy of ML systems.

As central components in critical data-driven decision-making systems, machine learning models must address a variety of security and privacy threats. These threats can be characterized using the traditional “CIA triad” of computer security. ML systems should protect the **Confidentiality** of user data against inference and reconstruction attacks [Fredrikson et al. 2015; Shokri et al. 2017; Carlini et al. 2019, 2021]. Moreover, the secrecy of trained models themselves can be at risk of model stealing attacks [Tramèr et al. 2016; Papernot et al. 2017]. The **Integrity** of ML systems can be compromised by adversarial examples [Biggio et al. 2013; Szegedy et al. 2014] and data poisoning attacks [Biggio et al. 2012; Chen et al. 2017]. Finally, resource-depletion attacks [Shumailov et al. 2020; Hong et al. 2020a] can threaten the **Availability** of ML systems.

In regard to these threats, we posit that the security role of foundation models in future machine learning systems will be akin to the role played by the operating system in traditional software systems. Due to its generality and ubiquity, a foundation model may become a single point of failure and thus a prime target for attacks against applications derived from this model. In turn however, a foundation model imbued with strong security and privacy properties could form the backbone for the design of a variety of secure and reliable ML applications. Of course, these applications may still have to be designed to enforce specific security and privacy guarantees (in the same way that software designers cannot rely on a secure operating system to protect against all security risks).

## Links

- Topic: [Privacy and security](/topics/privacy.md)
- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Subsection: [4.7.1 Risks.](/papers/foundation-models/4-7-1-risks-part-1.md)
- Subsection: [4.7.2 Opportunities.](/papers/foundation-models/4-7-2-opportunities.md)
- Previous section: [4.6.2 Data Hub Solution.](/papers/foundation-models/4-6-2-data-hub-solution-part-2.md)
- Next section: [4.7.1 Risks.](/papers/foundation-models/4-7-1-risks-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
