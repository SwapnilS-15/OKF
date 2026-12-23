---
type: Paper Section
title: "4.11.3 Characterizing model mechanisms. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.11 Interpretability › 4.11.3 Characterizing model mechanisms. (part 1 of 2), pp. 126–127."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.11 Interpretability", "4.11.3 Characterizing model mechanisms."]
pages: [126, 127]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=126"
    title: "On the Opportunities and Risks of Foundation Models, pp. 126–127"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.11.3 Characterizing model mechanisms. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.11 Interpretability › 4.11.3 Characterizing model mechanisms. · pp. 126–127*

[p. 126]

Deep understanding of systems is generally taken to mean understanding how a system performs: which knowledge and mechanisms does it contain, and how are these assembled to form the whole?

If this is indeed possible, characterizing the representations within foundation models and the mechanisms that operate on them will be central to satisfying the desire to thoroughly understand these proliferating models; and whether these mechanisms are many and specific or few and generalizable, they are at the core of the ability of foundation models to adopt a wide range of behaviors in varied tasks and domains.

[p. 127]

To make the notions of model representations and mechanisms concrete, consider a simple behavior exhibited by GPT-3: It was quickly observed what GPT-3 did when provided with examples of the addition of small numbers and then queried to perform addition of two new numbers: with high probability, it predicted the correct result of the addition [Branwen 2020; Brockman 2020]. When asking why GPT-3 performed as it did, one could find evidence in the input, like aspects of its prompt that highly affected its response (these might be the two numbers to be added, though not necessarily), or aspects of GPT-3’s training data that affected its response (these might be examples of addition, though not necessarily). Delving into the model, we may envision a deeper understanding of the mechanisms that GPT-3 uses to add a specific pair of numbers and the mechanism that it uses to add other arbitrary pairs of numbers. We may also envision a deeper understanding of whether these mechanisms are similar to the mathematical notion of ‘addition’ or merely correlated with this notion.

By understanding individual model mechanisms, we can build up a compositional understanding of complex behaviors of a foundation model. A task slightly more complex than the addition of numbers is solving mathematical word problems, in which numbers come with units and the problem is presented in natural language. Once we understand the mechanism (or mechanisms) by which a model performs addition, we can investigate whether this mechanism is used as an intermediate step in solving word problems. If the addition mechanism is used, we have built up our understanding of how the model solves word problems, we have increased confidence that the foundation model generalizes the notions of quantities and addition (not another correlation or heuristic), and, furthermore, we have increased confidence in our ability to predict the model’s why (which parts of the inputs it is attending to) and the output’s what (addition of two numbers). If the addition mechanism is not used, we may retain a healthy skepticism that this is truly addition, and we can investigate which representations and mechanisms are used instead.

It is important to be aware that there are many potential cases of more complex and concerning model mechanisms, for instance, the estimation of race from the characters in a name, or the pixels in an image. Establishing evidence of such a mechanism in a foundation model and its use can support a moral or legal responsibility to ban the model from tasks like predictive policing, marketing, loan applications, and surveillance at large.

## Links

- Topic: [Explainability and interpretability](/topics/explainability-and-interpretability.md)
- Continues in: [4.11.3 Characterizing model mechanisms. (part 2)](/papers/foundation-models/4-11-3-characterizing-model-mechanisms-part-2.md)
- Parent section: [4.11 Interpretability](/papers/foundation-models/4-11-interpretability.md)
- Previous section: [4.11.2 Explaining behavior.](/papers/foundation-models/4-11-2-explaining-behavior.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
