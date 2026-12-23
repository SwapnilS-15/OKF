---
type: Paper Section
title: "4.7.1 Risks. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.7 Security and privacy › 4.7.1 Risks. (part 1 of 2), pp. 105–106."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.7 Security and privacy", "4.7.1 Risks."]
pages: [105, 106]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=105"
    title: "On the Opportunities and Risks of Foundation Models, pp. 105–106"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.7.1 Risks. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.7 Security and privacy › 4.7.1 Risks. · pp. 105–106*

[p. 105]

**Single points of failure.** A foundation model that is adapted to a variety of applications represents a single point of failure for these applications. For example, data poisoning attacks on a foundation model, where an adversary inserts malicious examples into the training data, might impact all adapted applications as well. Similarly, adversarial examples against a foundation model (i.e., small input perturbations that cause the model to output very different features) could more easily transfer to adapted applications. Wallace et al. [2019] even find that a single adversarial trigger

78In this section, we focus on security for foundation models. Some applications of foundation models for security (e.g., detection of toxic content) are discussed in §5.2: misuse.

[p. 106]

added to any input can cause language models such as GPT-2 to output a predefined piece of text. A foundation model can also become a single point of failure for data privacy. If a foundation model is pretrained on a company’s private data and the model memorizes part of this data, all downstream applications could run the risk of exposing this data [Carlini et al. 2021]. The provider of a foundation model may also be a single point of trust for the privacy of application data. For example, the current API for GPT-3 requires that all (potentially sensitive) data used for fine-tuning or inference be uploaded to OpenAI’s servers. Designing a foundation model service that avoids this centralization of trust is an interesting problem.

If the parameters of a foundation model are public, model stealing attacks on adapted applications could be facilitated, as the attacker only needs to reverse-engineer the “delta” with respect to the public foundation model [Krishna et al. 2019] (e.g., a linear model trained on features extracted from a public frozen model).

Finally, denial-of-service attacks on the foundation model provider could also be a concern and might be exacerbated by querying the model with special high-cost inputs [Shumailov et al. 2020].

**Data poisoning.** Successful foundation models have so far been trained on large and often uncurated datasets scraped from the Web [Radford et al. 2021, 2019]. This permissive data collection — coupled with a lack of direct training supervision — facilitates poisoning attacks on a foundation model’s training data (e.g., injecting hateful speech targeted at a specific individual or company into a few outbound pages from Reddit). Worse, the power of poisoning attacks may be exacerbated by the growing size and accuracy of today’s models [Carlini 2021].

To illustrate, Schuster et al. [2021] show that a code auto-completion system trained with GPT-2 on Github data can be poisoned into suggesting insecure code snippets with the injection of only a few malicious files. Carlini and Terzis [2021] further show that targeted attacks against CLIP-style [Radford et al. 2021] models require modifying as little as two out of 3 million training examples.

**Function creep & dual use.** Foundation models learn general features that enable them to be easily adapted to a variety of tasks. This flexibility, however, raises concerns that foundation models could be used beyond their originally foreseen purposes — a risk commonly referred to as function creep or dual use. Examples of function creep in machine learning include overlearning [Song and Shmatikov 2019] and adversarial reprogramming [Elsayed et al. 2018].

To illustrate, CLIP was originally trained to solve the generic task of predicting image-text pairs, but in doing so also learned to capture rich facial features [Goh et al. 2021]. While CLIP’s “model card” explicitly places facial recognition and other surveillance technologies as out-of-scope, CLIP can certainly be re-purposed for such tasks [Radiya-Dixit and Tramèr 2021]. This example illustrates that it may be challenging to constrain (or even foresee) the possible nefarious uses of a foundation model when it is designed. §5.2: misuse provides further discussions on dual (mis)use of foundation models.

**Multimodal inconsistencies.** Multimodality may increase the attack surface of foundation models, by enabling adversaries to exploit inconsistencies across modalities. The possibility of such attacks was demonstrated in an (in)famous example of CLIP classifying an apple with the word “iPod” stuck to it as an iPod [Goh et al. 2021]. More generally, whenever a concept can be expressed using different modalities, inconsistencies across these modalities may be exploitable.

Such inconsistencies are particularly concerning when a foundation model is adapted to a task that primarily relies on only one of the learned modalities. For example, consider using features extracted from CLIP for facial recognition. This is a purely visual task, yet the adapted model’s

79https://github.com/openai/CLIP/blob/main/model-card.md. Accessed 06.30.2021

## Links

- Topic: [Privacy and security](/topics/privacy.md)
- Continues in: [4.7.1 Risks. (part 2)](/papers/foundation-models/4-7-1-risks-part-2.md)
- Parent section: [4.7 Security and privacy](/papers/foundation-models/4-7-security-and-privacy.md)
- Previous section: [4.7 Security and privacy](/papers/foundation-models/4-7-security-and-privacy.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
