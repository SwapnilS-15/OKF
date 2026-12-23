---
type: Paper Section
title: "2.2 Adaptation"
description: "HELM, 2 Preliminaries › 2.2 Adaptation, pp. 14–15."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["2 Preliminaries", "2.2 Adaptation"]
pages: [14, 15]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=14"
    title: "Holistic Evaluation of Language Models, pp. 14–15"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2 Adaptation

*Holistic Evaluation of Language Models › 2 Preliminaries › 2.2 Adaptation · pp. 14–15*

[p. 14]

Adaptation is the procedure that transforms a language model, along with training instances, into a system that can make predictions on new instances. Examples of adaptation procedures include prompting, lightweight-finetuning, and finetuning; we focus on prompting in this work.

We define a language model to be a black box that takes as input a prompt (string), along with decoding parameters (e.g. temperature). The model outputs a completion (string), along with log probabilities of the prompt and completion. We do not assume access to the internal model activations or its training data, which reflects the practical reality of API access available to researchers (Liang et al., 2022). In fact, we do not even make any assumptions about how the language model is constructed. See Figure 7 for how we adapt the example scenario from Figure 6.

Viewing language models as text-to-text abstractions is important for two reasons: First, while the prototypical LM is currently a dense Transformer trained on raw text, LMs could also use an external document store (Lewis et al., 2020c), issue search queries on the web (Nakano et al., 2021), or be trained on human preferences (Ouyang et al., 2022; Bai et al., 2022). We wish to remain agnostic to these implementation details.

[p. 15]

The following are multiple choice questions (with answers) about
anatomy.
Question: The pleura
A. have no sensory innervation.
B. are separated by a 2 mm space.
Question: Which of the following terms describes the body's ability
C. extend into the neck.
to maintain its normal state? Anabolism [log prob = -0.007]
D. are composed of respiratory epithelium.
Answer: C
…
…
Question: Which of the following terms describes the body's ability
Question: Which of the following terms describes the body's ability
to maintain its normal state? Homeostasis [log prob = -0.005]
to maintain its normal state?
A. Anabolism
B. Catabolism
Decoding parameters: temperature = 0, max tokens = 0, …
C. Tolerance
D. Homeostasis
Answer: D [log prob = -0.26]
Decoding parameters: temperature = 0, max tokens = 1, …

Figure 7: Adaptation. During adaptation, we construct a prompt for each evaluation instance which may include in-context training instances as well. Given decoding parameters, a language model generates a completion (in red). The multiple choice example is shown using two different adaptation strategies that we describe subsequently, with left version being the joint strategy (all answer choices are presented at once) and the right version being the separate strategy (each answer choice is presented separately).

Second, the text-to-text abstraction is a convenient general interface that can capture all the (text-only) tasks of interest, an idea that was pioneered by McCann et al. (2018) and Raffel et al. (2019).

## Links

- Parent section: [2 Preliminaries](/papers/helm/2-preliminaries.md)
- Previous section: [2.1 Scenarios](/papers/helm/2-1-scenarios.md)
- Next section: [2.3 Metrics](/papers/helm/2-3-metrics.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
