---
type: Model
title: ChatGPT
description: OpenAI's conversational assistant (November 2022), built on GPT-3.5/GPT-4 and trained like InstructGPT but optimized for dialogue; the baseline GPT-4 is compared against in Sparks of AGI.
tags: [model, openai, chatbot, gpt, llm]
aliases: [Chat GPT, gpt-3.5-turbo, GPT-3.5, chatgpt-v2, chatgpt-v3, chatgpt-v4]
organization: OpenAI
released: November 2022
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-5.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 5 of 6) (p. 10)"
  - id: s2
    resource: "/papers/llm-survey/1-introduction-part-1.md"
    title: "A Survey of Large Language Models: 1 INTRODUCTION (part 1 of 4) (pp. 1–2)"
  - id: s3
    resource: "/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md"
    title: "A Survey of Large Language Models: 3.1 Publicly Available Model Checkpoints or APIs (part 3 of 3) (p. 13)"
  - id: s4
    resource: "/papers/sparks-of-agi/1-introduction-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1 Introduction (part 1 of 3) (p. 4)"
  - id: s5
    resource: "/papers/sparks-of-agi/1-introduction-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1 Introduction (part 2 of 3) (pp. 4–6)"
  - id: s6
    resource: "/papers/sparks-of-agi/6-1-3-discussion.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 6.1.3 Discussion (p. 60)"
  - id: s7
    resource: "/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 4.3 Mathematical modeling in various domains (part 1 of 3) (pp. 37–38)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-3.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 3 of 3) (pp. 7–8)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md"
    title: "GPT-4 Technical Report: 2.2 Hallucinations (p. 46)"
---

# ChatGPT

## Summary

ChatGPT is OpenAI's conversation model, released in **November 2022** and built on GPT-3.5 and later GPT-4. It was trained like [InstructGPT](/topics/instructgpt.md) ("a sibling model to InstructGPT") but optimized for dialogue. Human-written conversations, with labelers playing both user and AI, were added to the InstructGPT data ([LLM survey 2.2, part 5](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-5.md), p. 10). Its launch set off a surge of LLM research.

## What the papers say

### A Survey of Large Language Models
- Strengths: "a vast store of knowledge, skill at reasoning on mathematical problems, tracing the context accurately in multi-turn dialogues, and aligning well with human values". Later, plugins added tools ([2.2, part 5](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-5.md), p. 10). See [tool use](/topics/tool-use.md).
- After ChatGPT's release, arXiv papers mentioning "large language model" rose from 0.40 to 8.58 per day ([1 Introduction](/papers/llm-survey/1-introduction-part-1.md), p. 2).
- The API model gpt-3.5-turbo belongs to the GPT-3.5 series ([3.1, part 3](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md), p. 13).

### Sparks of AGI
- ChatGPT is "a fine-tuned version of (an improved) GPT-3". It is the main comparison model throughout the paper. On the rhyming proof of infinitely many primes and the TikZ unicorn, "there is no comparison with the outputs from GPT-4" ([1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md), p. 4; [part 2](/papers/sparks-of-agi/1-introduction-part-2.md), p. 6).
- Theory of mind: ChatGPT does well on basic tests, but GPT-4 is more nuanced with multiple actors ([6.1.3](/papers/sparks-of-agi/6-1-3-discussion.md), p. 60). In mathematical modelling, ChatGPT "fails to make meaningful progress" where GPT-4 succeeds ([4.3](/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-1.md), p. 38).

### GPT-4 Technical Report
- Prompts sent to ChatGPT and the OpenAI API were used to compare GPT-4 with GPT-3.5. GPT-4's answers were preferred on 70.2% of 5,214 prompts ([4 Capabilities, part 3](/papers/gpt-4-technical-report/4-capabilities-part-3.md), p. 7).
- In internal adversarial factuality evals, GPT-4 is compared with three earlier GPT-3.5-based ChatGPT versions (chatgpt-v2 to v4) and beats the latest one by 19 percentage points (Figure 6, [5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), p. 10). GPT-4 was trained to hallucinate less "by leveraging data from prior models such as ChatGPT" ([System Card 2.2](/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md), p. 46).

## Related topics
- [InstructGPT](/topics/instructgpt.md) · [GPT-3](/topics/gpt-3.md) · [GPT-4](/topics/gpt-4.md)
- [RLHF](/topics/rlhf.md) · [Instruction tuning](/topics/instruction-tuning.md)
