---
type: Paper Section
title: "1.2 Social impact and the foundation models ecosystem (part 2 of 2)"
description: "Foundation Models report, 1 INTRODUCTION › 1.2 Social impact and the foundation models ecosystem (part 2 of 2), p. 9."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.2 Social impact and the foundation models ecosystem"]
pages: [9, 9]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=9"
    title: "On the Opportunities and Risks of Foundation Models, p. 9"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.2 Social impact and the foundation models ecosystem (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.2 Social impact and the foundation models ecosystem · p. 9*

[p. 9]

For deployment, adaptation is about creating a system, which requires potentially many different modules, custom rules (e.g., restrictions on the output space) or classifiers (e.g., for toxicity classification), and combination with other complementary signals (e.g., a question answering model’s generated answers would be validated against relevant documents). For example, a problematic model capable of generating toxic content might be tolerable if appropriate precautions are taken downstream. The extra application-specific logic is crucial for mitigating harms.

(5) **Deployment**: The direct social impact of an AI system occurs when it is deployed to people.

Though we would not want to deploy potentially harmful foundation models trained on questionable data, there might still be value in permitting them in research to advance scientific understanding, though one must still exercise caution. More generally, it is standard practice in large-scale deployments to conduct gradual releases, where deployment happens to an increasing fraction of users; this can partially mitigate any potential harms.

While this report is about foundation models, it is important to note that many of the impacts come from decisions made in other stages in the pipeline, and thoughtful monitoring and intervention is needed at every stage. While large organizations might own the entire pipeline, each stage could be performed by a different organization, e.g., a company which specializes in creating custom foundation models for various domains that application-developers can use.

**Think ecosystem, act model.** While the social impact depends on the whole ecosystem, it is still important to be able to reason about the social implications of a foundation model, given that many researchers’ and practitioners’ purview is restricted to the training stage. This is difficult because foundation models are unfinished intermediate objects that can be adapted to many downstream applications, sometimes by an entirely different entity for unforeseen purposes. What we need are two things: (i) surrogate metrics for a representative set of potential downstream evaluation (§4.4: evaluation), and (ii) a commitment to documenting these metrics [Mitchell et al. 2019] similar to data sheets for materials such as metals and plastics, which can be adapted to many downstream use cases.

Characterizing the potential downstream social impact of foundation models is challenging and demands a deep understanding of both the technological ecosystem and of society. One cannot fully assess the harms (§5.1: fairness) of a foundation model without recognizing how it will be deployed, and one cannot just define automatic metrics without considering the rich social and historical context.

## Links

- Previous part: [1.2 Social impact and the foundation models ecosystem (part 1)](/papers/foundation-models/1-2-social-impact-and-the-foundation-models-ecosystem-part-1.md)
- Next section: [1.3 The future of foundation models](/papers/foundation-models/1-3-the-future-of-foundation-models-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
