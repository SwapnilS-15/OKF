---
type: Paper Section
title: "7 Adaptation via prompting (part 2 of 2)"
description: "HELM, 7 Adaptation via prompting (part 2 of 2), p. 47."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["7 Adaptation via prompting"]
pages: [47, 47]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=47"
    title: "Holistic Evaluation of Language Models, p. 47"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7 Adaptation via prompting (part 2 of 2)

*Holistic Evaluation of Language Models › 7 Adaptation via prompting · p. 47*

[p. 47]

with Bach et al. (2022) introducing a repository for prompts. Since we more broadly view language models as interfaces, we treat prompts as user behavior rather than explicitly optimizing prompts (Shin et al., 2020; Zhou et al., 2022). Moving forward, we further expect that it may be desirable for language models to be interoperable meaning different models should be standardized such that they all work well for similar user prompting behavior. We provide initial evidence of how model performance varies in the exact string formatting of the inputs in §8.2: prompting-analysis.

**Adaptation strategy.** For many scenarios (e.g. language modeling, text summarization), the way to interact with a language model may appear clear. However, in the case of multiple choice classification, each instance has several answer choices as references (usually with one marked as correct). This structure affords flexibility in how to use a language model that traditionally does not exist in classification (where a model necessarily predicts a distribution over answer choices with the prediction being the argmax).

Prior work introduces two classes of approaches to address adaptation for multiple choice scenarios. The first is the separate approach employed by Brown et al. (2020), where each choice is independently scored by concatenating it with the question and computing its probability according to the LM. In this approach, the probabilities may be further calibrated by the probability the LM assigns to the answer choice alone. The second is the joint approach employed by Hendrycks et al. (2021c), where all the choices are concatenated with the question to form a prompt (e.g., “<question> A. <choice 1> B. <choice 2> Answer:”) and the LM predicts the choice index (e.g., A or B). This resembles how one might see a multiple choice question presented on an exam or test. In §8.2: prompting-analysis, we vary this adaptation strategy to test the influence on performance: we find the strategy significantly influences accuracy (among other metrics), and the most accurate strategy depends on the scenario (i.e. no strategy is uniformly more accurate).

## Links

- Previous part: [7 Adaptation via prompting (part 1)](/papers/helm/7-adaptation-via-prompting-part-1.md)
- Next section: [8 Experiments and results](/papers/helm/8-experiments-and-results.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
