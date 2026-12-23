---
type: Paper Section
title: "3 Deployment Preparation"
description: "GPT-4 Technical Report, 3 Deployment Preparation, p. 61."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["3 Deployment Preparation"]
pages: [61, 61]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=61"
    title: "GPT-4 Technical Report, p. 61"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3 Deployment Preparation

*GPT-4 Technical Report › 3 Deployment Preparation · p. 61*

[p. 61]

OpenAI has been iterating[21] on GPT-4 and our deployment plan since early August to prepare for a safer launch. We believe this has reduced the risk surface, though has not completely eliminated it. Today’s deployment represents a balance between minimizing risk from deployment, enabling positive use cases, and learning from deployment. Our work during the period consisted of the following interrelated steps:

1. Evaluation Approach (As Described Above) (a) Qualitative Evaluations (b) Quantitative Evaluations

2. Model Mitigations

3. System Safety Our approach involves combining model-level changes (like training the model to refuse certain requests) with system-level mitigations (like applying best practices to support the user in the user interface, and monitoring for violations of our usage policies). Evaluations with experts in specific domains helped to inform which automatic evaluations we built and which mitigations were most effective. We used these observations to retrain the model to be safer (e.g., by refusing harmful requests), improve our internal safety systems (e.g., to ensure that we can detect bad actors), and improve how users experience the model (e.g., to reduce risk of overreliance).

## Links

- Subsection: [3.1 Model Mitigations](/papers/gpt-4-technical-report/system-card/3-1-model-mitigations-part-1.md)
- Previous section: [2.13 Overreliance](/papers/gpt-4-technical-report/system-card/2-13-overreliance.md)
- Next section: [3.1 Model Mitigations](/papers/gpt-4-technical-report/system-card/3-1-model-mitigations-part-1.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
