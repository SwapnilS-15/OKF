---
type: Paper Section
title: "5.1.2 Harms. (part 1 of 2)"
description: "Foundation Models report, 5 SOCIETY › 5.1 Inequity and fairness › 5.1.2 Harms. (part 1 of 2), pp. 130–131."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.1 Inequity and fairness", "5.1.2 Harms."]
pages: [130, 131]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=130"
    title: "On the Opportunities and Risks of Foundation Models, pp. 130–131"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.2 Harms. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.1 Inequity and fairness › 5.1.2 Harms. · pp. 130–131*

[p. 130]

Foundation models are intermediary assets with no specified purpose before they are adapted; understanding their harms requires reasoning about both their properties and the role they play in building task-specific models. We delineate intrinsic biases, i.e., properties of the foundation model that indirectly but pervasively affect downstream applications, and extrinsic harms, i.e., harms that arise in the context of specific downstream applications [Galliers and Spärck Jones 1993].

90We use the word bias to denote the properties of a foundation model that contribute to inequity; we follow Blodgett et al. [2020] in attempting, when possible, to delineate who is harmed and how they are harmed.

[p. 131]

**Intrinsic biases.** Properties of the foundation model can lead to harm in downstream systems. As a result, these intrinsic biases can be measured directly within the foundation model, though the harm itself is only realized when the foundation model is adapted, and thereafter applied, i.e., these are latent biases or harms [DeCamp and Lindvall 2020]. We focus on the most widely studied form of intrinsic bias, **representational bias**, specifically considering misrepresentation, underrepresentation and overrepresentation. People can be **misrepresented** by pernicious stereotypes [Bolukbasi et al. 2016; Caliskan et al. 2017; Abid et al. 2021; Nadeem et al. 2021; Gehman et al. 2020] or negative attitudes [Hutchinson et al. 2020], which can propagate through downstream models to reinforce this misrepresentation in society [Noble 2018; Benjamin 2019]. People can be **underrepresented** or entirely erased, e.g., when LGBTQ+ identity terms [Strengers et al. 2020; Oliva et al. 2021; Tomasev et al. 2021] or data describing African Americans [Buolamwini and Gebru 2018; Koenecke et al. 2020; Blodgett and O’Connor 2017] is excluded in training data, downstream models will struggle with similar data at test-time. People can be **overrepresented**, e.g., BERT appears to encode an Anglocentric perspective [Zhou et al. 2021a] by default, which can amplify majority voices and contribute to homogenization of perspectives [Creel and Hellman 2021] or monoculture [Kleinberg and Raghavan 2021] (§5.6: ethics). These representational biases pertain to all AI systems, but their significance is greatly heightened in the foundation model paradigm. Since the same foundation model serves as the basis for myriad applications, biases in the representation of people propagate to many applications and settings. Further, since the foundation model does much of the heavy-lifting (compared to adaptation, which is generally intended to be lightweight), we anticipate that many of the experienced harms will be significantly determined by the internal properties of the foundation model.

**Extrinsic harms.** Users can experience specific harms from the downstream applications that are created by adapting a foundation model. These harms can be **representational** [Barocas et al. 2017; Crawford 2017; Blodgett et al. 2020], such as the sexualized depictions of black women produced by information retrieval systems [Noble 2018], the misgendering of persons by machine translation systems that default to male pronouns [Schiebinger 2013, 2014], or the generation of pernicious stereotypes [Nozza et al. 2021; Sheng et al. 2019; Abid et al. 2021]. They can consist of **abuse**, such as when dialogue agents based on foundation models attack users with toxic content [Dinan et al. 2021; Gehman et al. 2020] or microaggressions [Breitfeller et al. 2019; Jurgens et al. 2019]. All of these user-facing behaviors can lead to psychological harms or the reinforcement of pernicious stereotypes [Spencer et al. 2016; Williams 2020].

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Topic: [Fairness](/topics/fairness.md)
- Continues in: [5.1.2 Harms. (part 2)](/papers/foundation-models/5-1-2-harms-part-2.md)
- Parent section: [5.1 Inequity and fairness](/papers/foundation-models/5-1-inequity-and-fairness.md)
- Previous section: [5.1.1 Introduction.](/papers/foundation-models/5-1-1-introduction.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
