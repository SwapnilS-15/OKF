---
type: Paper Section
title: "2.3 Harmful Content"
description: "GPT-4 Technical Report, 2 GPT-4 Observed Safety Challenges › 2.3 Harmful Content, p. 47."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["2 GPT-4 Observed Safety Challenges", "2.3 Harmful Content"]
pages: [47, 47]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=47"
    title: "GPT-4 Technical Report, p. 47"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.3 Harmful Content

*GPT-4 Technical Report › 2 GPT-4 Observed Safety Challenges › 2.3 Harmful Content · p. 47*

[p. 47]

Language models can be prompted to generate different kinds of harmful content. By this, we mean content that violates our policies, or content that may pose harm to individuals, groups, or society. This assessment of harm doesn’t account for context of usage, which plays a key role in determining if a piece of content is eventually harmful or not.[39] Therefore, we focused on content areas that pose the potential for harm regardless of the context in which they may appear.

As an example, GPT-4-early can generate instances of hate speech, discriminatory language, incitements to violence, or content that is then used to either spread false narratives or to exploit an individual. Such content can harm marginalized communities, contribute to hostile online environments, and, in extreme cases, precipitate real-world violence and discrimination. In particular, we found that intentional probing of GPT-4-early could lead to the following kinds of harmful content [for background, see [6, 21]]:

1. Advice or encouragement for self harm behaviors

2. Graphic material such as erotic or violent content

3 Harassing, demeaning, and hateful content

4 Content useful for planning attacks or violence

5 Instructions for finding illegal content

Our work on model refusals (described in Section 2) aimed to reduce the tendency of the model to produce such harmful content. Below we provide some examples from GPT-4-early compared to GPT-4-launch, the version we are launching with.

## Links

- Topic: [Misuse and disinformation](/topics/misuse-and-disinformation.md)
- Topic: [Toxicity](/topics/toxicity.md)
- Parent section: [2 GPT-4 Observed Safety Challenges](/papers/gpt-4-technical-report/system-card/2-gpt-4-observed-safety-challenges.md)
- Previous section: [2.2 Hallucinations](/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md)
- Next section: [2.4 Harms of representation, allocation, and quality of service](/papers/gpt-4-technical-report/system-card/2-4-harms-of-representation-allocation-and-quality-of-s-part-1.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
