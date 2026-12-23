---
type: Paper
title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
description: Microsoft Research's 2023 qualitative study of an early, text-only GPT-4, arguing it shows early, incomplete signs of artificial general intelligence while documenting its limits.
tags: [paper, gpt-4, agi, evaluation, microsoft-research]
aliases: [Sparks of AGI, Sparks paper, Bubeck et al. 2023, AGI paper]
authors: Sébastien Bubeck, Varun Chandrasekaran, Ronen Eldan, Johannes Gehrke, et al. (Microsoft Research)
year: 2023
pages_total: 155
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/sparks-of-agi/abstract.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: Abstract (p. 1)"
  - id: s2
    resource: "/papers/sparks-of-agi/1-introduction-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1 Introduction (part 1 of 3) (p. 4)"
  - id: s3
    resource: "/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1.1 Our approach to studying GPT-4’s intelligence (part 1 of 2) (pp. 6–8)"
  - id: s4
    resource: "/papers/sparks-of-agi/1-introduction-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1 Introduction (part 2 of 3) (pp. 4–6)"
  - id: s5
    resource: "/papers/sparks-of-agi/1-2-organization-of-our-demonstration-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1.2 Organization of our demonstration (part 1 of 4) (pp. 8–9)"
  - id: s6
    resource: "/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 3.1.1 Coding challenges (part 1 of 2) (pp. 21–22)"
  - id: s7
    resource: "/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.2 Performance on mathematical problem datasets (part 1 of 2) (pp. 35–36)"
  - id: s8
    resource: "/papers/sparks-of-agi/5-interaction-with-the-world.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 5 Interaction with the world (p. 43)"
  - id: s9
    resource: "/papers/sparks-of-agi/7-discriminative-capabilities.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 7 Discriminative capabilities (p. 69)"
  - id: s10
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 1 of 2) (p. 93)"
---

# Sparks of Artificial General Intelligence: Early experiments with GPT-4

**Authors:** Sébastien Bubeck, Varun Chandrasekaran, Ronen Eldan, Johannes Gehrke and others (Microsoft Research) · **Pages:** 155 · **Source PDF:** `data/raw/AGI.pdf`

## What it is

The authors studied an **early, text-only version of [GPT-4](/topics/gpt-4.md)** while OpenAI was still developing it. Their main claim is that GPT-4 "could reasonably be viewed as an early (yet still incomplete) version of an artificial general intelligence (AGI) system" ([Abstract](/papers/sparks-of-agi/abstract.md), p. 1). They define AGI as systems with broad intelligence, including reasoning, planning and learning from experience, at or above human level ([1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md), p. 4). See [artificial general intelligence](/topics/artificial-general-intelligence.md).

## Method

The study does not lean on standard benchmarks, which GPT-4 may have seen during training (see [data contamination](/topics/data-contamination.md)). It takes an approach "closer to traditional psychology", using new and difficult tasks to show GPT-4 goes beyond memorization ([1.1 Our approach](/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-1.md), pp. 6–7). All quantitative results are estimates, because the final GPT-4 differs from the version they tested ([1 Introduction, part 2](/papers/sparks-of-agi/1-introduction-part-2.md), p. 4).

## Key findings (by section)

- **Language and integration** (§2): mastery of natural language, combining skills across fields and formats (e.g. a proof of the infinitude of primes as a rhyming poem, a unicorn drawn in TikZ) ([1.2 Organization](/papers/sparks-of-agi/1-2-organization-of-our-demonstration-part-1.md), p. 8).
- **Coding** (§3): beats other LLMs on HumanEval. On 100 fresh LeetCode problems it reaches 38.0% pass@1 overall, close to LeetCode users (38.2%). See [code generation](/topics/code-generation.md) and [3.1.1 Coding challenges](/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md) (p. 21).
- **Mathematics** (§4): 87.1% on GSM8K and 42.5% on MATH, above text-davinci-003 and Minerva, but still basic mistakes and far from research level. See [mathematical reasoning](/topics/mathematical-reasoning.md) and [4.2](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md) (p. 36).
- **Interaction with the world** (§5): [tool use](/topics/tool-use.md) (search, calculators, APIs) and text-based games ([5 Interaction with the world](/papers/sparks-of-agi/5-interaction-with-the-world.md), p. 43).
- **Interaction with humans** (§6): advanced [theory of mind](/topics/theory-of-mind.md) and post-hoc [explainability](/topics/explainability-and-interpretability.md).
- **Discriminative tasks** (§7): spotting personally identifiable information, answering misconception-prone questions (TruthfulQA), and acting as a judge ([7 Discriminative capabilities](/papers/sparks-of-agi/7-discriminative-capabilities.md), p. 69).
- **Limitations** (§8): no inner scratchpad or planning, which the authors link to next-word prediction. See [planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md).
- **Societal influences** (§9): erroneous generations, misinformation and manipulation, bias, jobs and economics. See [misuse and disinformation](/topics/misuse-and-disinformation.md), [bias](/topics/bias-and-stereotypes.md), [economic impacts](/topics/economic-impacts.md).
- **Directions** (§10): needs include confidence calibration, long-term memory, continual learning, personalization, planning and conceptual leaps, transparency, and possibly a "slow-thinking" mechanism on top of next-word prediction ([10.2](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md), pp. 93–94).

## Related
- [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md): OpenAI's own report on the final model.
- Topics: [GPT-4](/topics/gpt-4.md), [ChatGPT](/topics/chatgpt.md), [emergent abilities](/topics/emergent-abilities.md), [hallucination](/topics/hallucination.md).
