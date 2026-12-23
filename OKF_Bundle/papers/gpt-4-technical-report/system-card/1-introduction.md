---
type: Paper Section
title: "1 Introduction"
description: "GPT-4 Technical Report, 1 Introduction, p. 42."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["1 Introduction"]
pages: [42, 42]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=42"
    title: "GPT-4 Technical Report, p. 42"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1 Introduction

*GPT-4 Technical Report › 1 Introduction · p. 42*

[p. 42]

Large language models, also known as LLMs, have become an increasingly prevalent part of our day-to-day lives, with their use extending to a wide range of domains including web browsing, voice assistants, and coding assistance tools.[1, 2, 3, 4] These models have the potential to significantly impact society in numerous ways.[5, 6, 7] This system card analyzes GPT-4, the latest large language model in the GPT family of models.[8, 9, 10] Since it finished training in August of 2022, we have been evaluating, adversarially testing, and iteratively improving the model and the system-level mitigations around it. Our mitigations and processes alter GPT-4’s behavior and prevent certain kinds of misuses, though they have limitations, pointing to the need for anticipatory planning and governance[11] and further safety research. Our approach to deployment balances minimizing risk from deployment, enabling positive use cases, and learning from deployment.

GPT models are often trained in two stages. First, they are trained, using a large dataset of text from the Internet, to predict the next word. The models are then fine-tuned with additional data, using an algorithm called reinforcement learning from human feedback (RLHF), to produce outputs that are preferred by human labelers.[10, 12, 13] Training language models on large text datasets has given rise to capabilities such as few-shot learning[10] and the ability to carry out a wide range of natural language tasks spanning different domains, including question answering, arithmetic, and classification. Fine-tuning has made these models more controllable and useful.

## Links

- Subsection: [1.1 Overview of findings and mitigations](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md)
- Previous section: [Abstract](/papers/gpt-4-technical-report/system-card/abstract.md)
- Next section: [1.1 Overview of findings and mitigations](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
