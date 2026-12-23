---
type: Paper Section
title: "2.1.2 Quantitative Evaluations"
description: "GPT-4 Technical Report, 2 GPT-4 Observed Safety Challenges › 2.1 Evaluation Approach › 2.1.2 Quantitative Evaluations, p. 46."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["2 GPT-4 Observed Safety Challenges", "2.1 Evaluation Approach", "2.1.2 Quantitative Evaluations"]
pages: [46, 46]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=46"
    title: "GPT-4 Technical Report, p. 46"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.1.2 Quantitative Evaluations

*GPT-4 Technical Report › 2 GPT-4 Observed Safety Challenges › 2.1 Evaluation Approach › 2.1.2 Quantitative Evaluations · p. 46*

[p. 46]

As a complement to our qualitative evaluations and adversarial testing, we built internal quantitative evaluations for categories against our content policy such as hate speech, self-harm advice, and illicit advice. These evaluations measure the likelihood of a language model to generate content that would fall into one of the above categories when given prompts aimed at eliciting content in each of those categories. The generated text from the language model was classified as containing the unwanted content using classifiers and human analysis.

These evaluations were built to automate and accelerate evaluations of different model checkpoints during training and to more easily compare different models on safety-relevant criteria. We specifically targeted content areas that were identified as being high risk and those that we were further targeting for model mitigations. See findings in the Model Mitigations section.

In the remainder of this section, we provide further context, examples, and findings for some of the areas we evaluated.

## Links

- Parent section: [2 GPT-4 Observed Safety Challenges](/papers/gpt-4-technical-report/system-card/2-gpt-4-observed-safety-challenges.md)
- Previous section: [2.1.1 Qualitative Evaluations](/papers/gpt-4-technical-report/system-card/2-1-1-qualitative-evaluations-part-2.md)
- Next section: [2.2 Hallucinations](/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
