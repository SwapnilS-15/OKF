---
type: Concept
title: Planning limitations of autoregressive models
description: Next-word prediction gives a model no inner scratchpad, so GPT-4 struggles with tasks that need working memory, planning ahead, or a discontinuous "Eureka" leap.
tags: [concept, limitations, gpt-4, reasoning, architecture]
aliases: [lack of planning, next-word prediction limitations, autoregressive limitations, working memory, scratchpad]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 8 Limitations of autoregressive architecture highlighted by GPT-4 (p. 76)"
  - id: s2
    resource: "/papers/sparks-of-agi/8-1-warm-up-with-two-basic-examples.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 8.1 Warm-up with two basic examples (pp. 76–77)"
  - id: s3
    resource: "/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 8.2 Lack of planning in arithmetic/reasoning problems (part 1 of 2) (pp. 77–78)"
  - id: s4
    resource: "/papers/sparks-of-agi/8-3-lack-of-planning-in-text-generation-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 8.3 Lack of planning in text generation (part 2 of 2) (pp. 80–81)"
  - id: s5
    resource: "/papers/sparks-of-agi/4-1-3-analysis-of-the-limitations-highlighted-by-conver-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.1.3 Analysis of the limitations highlighted by conversation (part 1 of 2) (pp. 34–35)"
  - id: s6
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 2 of 2) (p. 94)"
  - id: s7
    resource: "/papers/llm-survey/6-4-1-the-overall-framework.md"
    title: "A Survey of Large Language Models: 6.4.1 The Overall Framework (p. 54)"
---

# Planning limitations of autoregressive models

## Summary

Section 8 of [Sparks of AGI](/papers/sparks-of-agi/overview.md) argues that some of GPT-4's flaws "seem to be inherent to the next-word prediction paradigm" ([8 Limitations of autoregressive architecture](/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md), p. 76). The architecture has no "inner dialogue" or "scratchpad" for multi-step computations, apart from the text it writes out. Prompting the model to work step by step helps on some tasks but not on others.

## What the papers say

### Sparks of AGI
- **No inner dialogue:** asked "how many prime numbers…" directly, the model has to answer in essentially one feed-forward pass, which "cannot implement a 'for loop'". A human would use a scratchpad ([8.1 Warm-up](/papers/sparks-of-agi/8-1-warm-up-with-two-basic-examples.md), pp. 76–77).
- **Tiny working memory in arithmetic:** for expressions like a·b + c·d with single digits, GPT-4 answered directly with only 58% accuracy. Accuracy fell to 16% for numbers 10–19, 12% for 20–39, and 0 for 99–199. Writing out intermediate steps raises accuracy easily ([8.2 Lack of planning in arithmetic](/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md), p. 77).
- **Incremental vs discontinuous tasks:** incremental tasks (summaries, factual answers, rhyme-scheme poems, standard math procedures) can be solved one word at a time. Discontinuous tasks need a "Eureka" idea (a creative formula use, a joke or riddle, a scientific hypothesis), and the model struggles with them ([8.3 Lack of planning in text generation](/papers/sparks-of-agi/8-3-lack-of-planning-in-text-generation-part-2.md), pp. 80–81).
- **Math critique:** training data shows solutions as a linear exposition, so the model has "no incentive to engage in an 'inner dialogue'" that guesses, checks and backtracks ([4.1.3 Analysis of limitations](/papers/sparks-of-agi/4-1-3-analysis-of-the-limitations-highlighted-by-conver-part-1.md), p. 34).
- **Proposed direction:** a "slow-thinking" mechanism that uses next-word prediction as a subroutine and can plan, explore, verify and keep a working memory ([10.2](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-2.md), p. 94).

### Related work in other papers
- [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md) is the prompting-side fix that lets a model use generated tokens as working memory. The [LLM survey](/papers/llm-survey/overview.md) also covers explicit [planning](/papers/llm-survey/6-4-1-the-overall-framework.md) frameworks for LLMs (p. 54).

## Related topics
- [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md)
- [Mathematical reasoning](/topics/mathematical-reasoning.md)
- [Artificial general intelligence](/topics/artificial-general-intelligence.md)
- [Transformer](/topics/transformer.md)
