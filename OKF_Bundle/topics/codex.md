---
type: Model
title: Codex
description: OpenAI's GPT model fine-tuned on GitHub code (July 2021); code-davinci-002 became the GPT-3.5 base model and was the strongest reasoning model in HELM.
tags: [model, openai, code, gpt]
aliases: [code-davinci-002, code-davinci, Codex (code-davinci-002), Chen et al. 2021]
organization: OpenAI
released: July 2021
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 4 of 6) (pp. 9–10)"
  - id: s2
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 3 of 6) (pp. 8–9)"
  - id: s3
    resource: "/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md"
    title: "A Survey of Large Language Models: 3.1 Publicly Available Model Checkpoints or APIs (part 3 of 3) (p. 13)"
  - id: s4
    resource: "/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md"
    title: "A Survey of Large Language Models: 6.3.3 Further Discussion on CoT Prompting (pp. 53–54)"
  - id: s5
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s6
    resource: "/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 3.1.1 Coding challenges (part 1 of 2) (pp. 21–22)"
---

# Codex

## Summary

Codex was introduced by OpenAI in **July 2021** as "a GPT model fine-tuned on a large corpus of GitHub code". It could solve very difficult programming problems and also improved math problem solving a lot. Training on code was one of OpenAI's two main ways to improve [GPT-3](/topics/gpt-3.md) ([LLM survey 2.2, part 4](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md), p. 9). The [HumanEval](/topics/humaneval.md) benchmark comes from the Codex paper.

## What the papers say

### A Survey of Large Language Models
- Listed at 12B, based on GPT-3, trained on 100B tokens (Table 1, [2.2, part 3](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md)).
- **code-davinci-002** is the base model of the GPT-3.5 series ([3.1, part 3](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md), p. 13).
- Training on code is widely hypothesized to be the source of [chain-of-thought](/topics/chain-of-thought-prompting.md) reasoning ability, though there are no public ablations yet ([6.3.3](/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md), p. 53).

### HELM
- "The code models, especially code-davinci-002, consistently outperform the text models, even on synthetic reasoning scenarios posed in natural language". On GSM8K code-davinci-002 reaches **52.1%**, against 35.0% for the next model, and no other model exceeds 16% ([1.2 Empirical findings, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8).

### Sparks of AGI
- On 100 fresh LeetCode problems, Codex (code-davinci-002) reaches 13.0% pass@1 overall, against 38.0% for GPT-4 and 19.0% for text-davinci-003 ([3.1.1 Coding challenges](/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md), p. 21).

## Related topics
- [Code generation](/topics/code-generation.md) · [HumanEval](/topics/humaneval.md)
- [GPT-3](/topics/gpt-3.md) · [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md)
- [Mathematical reasoning](/topics/mathematical-reasoning.md)
