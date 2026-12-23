---
type: Paper Section
title: "2.5.1 Impact on AI-infused application developers’ development process."
description: "Foundation Models report, 2 CAPABILITIES › 2.5 Interaction › 2.5.1 Impact on AI-infused application developers’ development process., pp. 44–45."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.5 Interaction", "2.5.1 Impact on AI-infused application developers’ development process."]
pages: [44, 45]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=44"
    title: "On the Opportunities and Risks of Foundation Models, pp. 44–45"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.5.1 Impact on AI-infused application developers’ development process.

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.5 Interaction › 2.5.1 Impact on AI-infused application developers’ development process. · pp. 44–45*

[p. 44]

How will foundation models transform the way developers create AI-infused applications? Despite the monumental progress in machine learning algorithms and systems infrastructure, some point out that designing novel and positive forms of human-AI interaction remains difficult [Dove et al. 2017; Cooper et al. 2014]. The vast amount of data, computing resources, and skills needed to create a powerful task-specific model is frequently in conflict with the iterative prototyping process necessary to elicit and satisfy users’ needs and values [Yang et al. 2016]. This challenge is further

[p. 45]

compounded by the fact that AI responses can be unpredictable, and models can produce a vast generative output space, making it difficult for people to build effective mental models of their performance. There has already been some progress on tackling these challenges in the form of work on interactive machine learning (e.g., Crayon [Fails and Olsen 2003], Regroup [Amershi et al. 2012]) and design frameworks for conveying uncertainty in AI to end-users (e.g., principles of mixedinitiative [Horvitz 1999]). However, more work is still needed to overcome these obstacles [Yang et al. 2020].

Foundation models pose important opportunities to address many of the challenges mentioned above. For instance, language-based foundation models’ ability to take natural language as input, and to generalize to many downstream tasks, could significantly lower the difficulty “threshold” [Myers et al. 2000] for application development, i.e., by enabling the development of sophisticated models without having to collect significant amounts of data and train large models from scratch. This could enable even non-ML experts to quickly prototype AI-infused applications. At the same time, the powerful generative and potentially multi-modal capabilities of foundation models could offer a far higher “ceiling” [Myers et al. 2000] of what types of interactions are achievable both in terms of their quality and diversity as we will discuss below. However, how successfully we can leverage these capacities will depend on how effectively we can wrangle foundation models into forms that will be more manageable by application developers.

Unfortunately, the same generalizability and high ceiling that give foundation models their edge can also make these models difficult to work with, as they may be even more unpredictable and complex than single-purpose AI models. Indeed, recent work has shown that it can be difficult to make models like GPT-3 consistently perform the intended task [Reynolds and McDonell 2021], while understanding what it is capable of is still an active area of research [Hendrycks et al. 2021a]. In an effort to improve the reliability and trustworthiness of AI-infused applications, we recommend that future work should continue to investigate how to achieve more predictable and robust behaviors from foundation models (e.g., through fine-tuning, or in cases where the main mode of interaction is natural language prompt, through prompt-engineering [Reynolds and McDonell 2021; Liu et al. 2021d], calibrating [Zhao et al. 2021], or pre-formatting a task-specific endpoint. Please see §4.8: robustness for more details).

## Links

- Parent section: [2.5 Interaction](/papers/foundation-models/2-5-interaction.md)
- Previous section: [2.5 Interaction](/papers/foundation-models/2-5-interaction.md)
- Next section: [2.5.2 Impact on end-user interaction with AI-infused applications.](/papers/foundation-models/2-5-2-impact-on-end-user-interaction-with-ai-infused-ap.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
