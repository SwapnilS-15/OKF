---
type: Paper Section
title: "2.4.3 Future challenges in reasoning."
description: "Foundation Models report, 2 CAPABILITIES › 2.4 Reasoning and search › 2.4.3 Future challenges in reasoning., p. 43."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.4 Reasoning and search", "2.4.3 Future challenges in reasoning."]
pages: [43, 43]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=43"
    title: "On the Opportunities and Risks of Foundation Models, p. 43"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.4.3 Future challenges in reasoning.

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.4 Reasoning and search › 2.4.3 Future challenges in reasoning. · p. 43*

[p. 43]

Due to the intrinsic difficulty of these problems, high-quality annotated data is scarce and harder to collect compared to raw images and text. There have been several attempts towards alleviating this issue. In mathematics, researchers proposed to generate synthetic theorems in the hope of generalizing to realistic theorems [Wang and Deng 2020; Wu et al. 2021a; Firoiu et al. 2021; Zhou et al. 2021c]. Another approach is to design self-supervised tasks to augment datasets [Yasunaga and Liang 2020; Ren et al. 2020; Han et al. 2021; Rozière et al. 2021; Yasunaga and Liang 2021], or better pretraining objectives [Wu et al. 2021f]. However, we still lack general principled approaches in designing self-supervised tasks, as most of the existing works are tailored to specific problem setups [Yasunaga and Liang 2020; Ren and Leskovec 2020; Han et al. 2021]. Building a foundation model will encourage a unifying framework of constructing a suite of self-supervised tasks that can be applied to all reasoning problems. In addition, interactivity (§2.5: interaction) could, with enough scalability, alleviate the data scarcity problem by bringing humans into the loop to minimally guide the learning curriculum or data augmentation process, for example, in selecting axioms to add or conjectures to explore, while interactive tools themselves are a motivating use of foundation models for reasoning [Han et al. 2021; Chen et al. 2021f] in assisting people with the most cognitively demanding or laborious aspects. Interpretation-friendly interactive tools could find further applications in education by assisting humans in learning with the help of highly capable foundation models (§3.3: education).

Improving the high-level reasoning capabilities is a core challenge for existing foundation models. Humans perform abstract reasoning and high-level planning in tackling difficult problem-solving tasks [Miller et al. 1960]. For example, when building a software tool or proving a theorem, we often start with a high-level sketch before delving into the low-level details [Koedinger and Anderson 1990]. Existing foundation models are not trained to generate such high-level plans. Instead, they often focus solely on predicting the next low-level steps [Polu and Sutskever 2020; Han et al. 2021; Chen et al. 2021f]. Unfortunately, to train foundation models to emulate human-like reasoning, we again face a data collection challenge. Although such data does exist in limited settings [Li et al. 2021b], in general, data for high-level reasoning is scarce and difficult to collect. One line of research is to let abstract and modular hierarchy to emerge by itself during learning [Ellis et al. 2021; Hong et al. 2021], but it still remains an open question how to scale these approaches to more general and realistic settings.

Aside from these challenges, there exist many open questions that are also essential to topics discussed in other sections. What constitutes a good architecture for reasoning reliably (§4.1: modeling)? How can we understand and interpret these models theoretically (§4.10: theory and practically §4.11: interpretability)? Can we train robust reasoning models that could generalize to out-of-domain problems (§4.8: robustness and §4.3: adaptation)? We believe research about foundation models on each of these fronts can greatly broaden their impact for the field of reasoning.

## Links

- Parent section: [2.4 Reasoning and search](/papers/foundation-models/2-4-reasoning-and-search.md)
- Previous section: [2.4.2 What’s the role of foundation models?](/papers/foundation-models/2-4-2-whats-the-role-of-foundation-models.md)
- Next section: [2.5 Interaction](/papers/foundation-models/2-5-interaction.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
