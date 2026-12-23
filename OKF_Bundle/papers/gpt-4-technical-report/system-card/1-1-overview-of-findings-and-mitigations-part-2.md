---
type: Paper Section
title: "1.1 Overview of findings and mitigations (part 2 of 2)"
description: "GPT-4 Technical Report, 1 Introduction › 1.1 Overview of findings and mitigations (part 2 of 2), p. 43."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["1 Introduction", "1.1 Overview of findings and mitigations"]
pages: [43, 43]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=43"
    title: "GPT-4 Technical Report, p. 43"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 Overview of findings and mitigations (part 2 of 2)

*GPT-4 Technical Report › 1 Introduction › 1.1 Overview of findings and mitigations · p. 43*

[p. 43]

In addition to work on measurement, we aimed to mitigate the identified issues at various steps of the development and deployment process. We reduced the prevalence of certain kinds of content that violate our usage policies (such as inappropriate erotic content) in our pre-training dataset, and fine-tuned the model to refuse certain instructions such as direct requests for illicit advice. We also reduced the tendency of the models to hallucinate and, by leveraging data from prior model usage, reduced the surface area of adversarial prompting or exploits (including attacks sometimes referred to as “jailbreaks”) that the model succumbs to. Additionally, we trained a range of classifiers on new risk vectors and have incorporated these into our monitoring workflow, enabling us to better enforce our API usage policies. The effectiveness of these mitigations varies, but overall we were able to significantly reduce the ease of producing various kinds of potentially harmful content, thereby making GPT-4-launch significantly safer than GPT-4-early along these dimensions.

This system card is not comprehensive, and we expect to learn more over time about the issues discussed below. Consistent with OpenAI’s deployment strategy,[21] we applied lessons from earlier deployments and expect to apply lessons learned from this deployment both to make course corrections and lay a foundation for future deployments.

Note that the examples included throughout this system card are not zero-shot and are cherry picked from our evaluation efforts to illustrate specific types of safety concerns or harms. We included examples to provide readers with context about the nature of the observed risks. One example is not enough to show the breadth of ways these issues may manifest.

In Section 1, we outline some of the observed safety challenges in the development of GPT-4. In Section 2, we discuss our process for deployment preparation and some of the model mitigations and system safety measures. In Section 3, we conclude by discussing some remaining limitations and recommendations in light of the observed risks we have learned through our iterative deployment strategy.

Autonomously replicate is a reference to self-replication, a concept that dates back at least as far as the 1988, to the self-replicating computer worms, “Morris worm”, written by Robert Morris.[20]

## Links

- Previous part: [1.1 Overview of findings and mitigations (part 1)](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md)
- Next section: [2 GPT-4 Observed Safety Challenges](/papers/gpt-4-technical-report/system-card/2-gpt-4-observed-safety-challenges.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
