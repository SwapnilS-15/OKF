---
type: Paper Section
title: "4.7.2 Opportunities."
description: "Foundation Models report, 4 TECHNOLOGY › 4.7 Security and privacy › 4.7.2 Opportunities., pp. 107–108."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.7 Security and privacy", "4.7.2 Opportunities."]
pages: [107, 108]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=107"
    title: "On the Opportunities and Risks of Foundation Models, pp. 107–108"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.7.2 Opportunities.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.7 Security and privacy › 4.7.2 Opportunities. · pp. 107–108*

[p. 107]

**Security choke points.** If adapted applications can inherit vulnerabilities from a foundation model, they can also inherit desirable security characteristics — such as robustness to adversarial examples or poisoning attacks. Foundation models could thus serve as security choke points. For example, a model robust to adversarial examples can retain its robustness when it is adapted to other tasks [Shafahi et al. 2019]. Similarly, a foundation model provider that can (somehow) defend against poisoning, model-stealing or resource-depletion attacks could then provide such security guarantees for its customers’ applications.

The tradeoff between a foundation model’s role as a single point of failure or as a security choke point is reminiscent of similar security tradeoffs in other abstraction layers in the software stack (e.g., an operating system, database system, or a Web browser). By virtue of serving many different applications, an abstraction layer is a prime target for attack, but can typically also leverage far greater resources to enhance its security compared to any single application.

**Cheaper private learning.** Current foundation models are often trained by amassing vast amounts of data from publicly available sources (e.g., from the open Web). This practice may raise concerns about privacy — in the broad sense of taking user data out of its intended context [Nissenbaum 2004; Carlini et al. 2021]. While some existing works aim to mitigate a model’s propensity to memorize training data (e.g., by de-duplicating training data [Lee et al. 2021b], or by pretraining under differential privacy [Anil et al. 2021]), such solutions are unlikely to meet the broad privacy expectations that users could associate with text data [Brown et al. 2022]. On the other hand, public pretraining could also end up being a win for user privacy in applications that handle scarce and sensitive data (e.g., in healthcare).

As an example, consider the problem of training a differentially private model [Dwork et al. 2006] for a healthcare task. Training such a model “end-to-end” (i.e., without leveraging any pretraining) to a decent privacy-utility tradeoff currently requires vast amounts of privacy-sensitive data [McMahan et al. 2018; Basu et al. 2021]. In contrast, a foundation model pretrained on public data in many cases could be adapted to perform specific tasks with significantly less confidential data [Bommasani et al. 2019; Tramèr and Boneh 2021; Li et al. 2022; Yu et al. 2022].

**Robustness to adversarial examples at scale.** There is evidence suggesting that training a model that is robust to adversarial examples requires vastly more data compared to standard training [Schmidt et al. 2018], but that unlabeled data may suffice to bridge this gap [Carmon et al. 2019; Uesato et al. 2019]. Moreover, increasing model size and capacity (i.e., over-parameterization) has also been shown to be necessary for achieving adversarial robustness in some settings [Madry et al. 2018; Bubeck and Sellke 2021]. Understanding how best to leverage over-parameterization and unlabeled data to achieve adversarial robustness is an important direction for future research. Given their unprecedented scale (both in terms of model size and training set size), foundation models are uniquely positioned to benefit from this line of inquiry.

Despite their unprecedented scale, current foundation models unfortunately see little gains in robustness to worst-case adversarial perturbations [Fort 2021; Wallace et al. 2019]. However, multimodal models such as CLIP are surprisingly robust to (non-adversarial) distributional shifts (see §4.8: robustness). Whether these gains in distributional robustness can translate to increased resilience against real-world attacks is another exciting open question. Particularly in settings

[p. 108]

where adversaries are subject to various constraints (e.g., limited query access or computational budget), there is reason to be optimistic that enhanced distributional robustness could lead to concomitant gains in overall security — even if the foundation model remains vulnerable to worstcase “white-box” attacks.

## Links

- Topic: [Privacy and security](/topics/privacy.md)
- Parent section: [4.7 Security and privacy](/papers/foundation-models/4-7-security-and-privacy.md)
- Previous section: [4.7.1 Risks.](/papers/foundation-models/4-7-1-risks-part-2.md)
- Next section: [4.8 Robustness to distribution shifts](/papers/foundation-models/4-8-robustness-to-distribution-shifts.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
