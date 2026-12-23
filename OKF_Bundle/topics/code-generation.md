---
type: Concept
title: Code generation
description: LLMs writing, understanding and executing code; measured with HumanEval, LeetCode and Codeforces, and linked to reasoning ability.
tags: [capability, code, programming, evaluation]
aliases: [coding, programming, code synthesis, code LLMs, LeetCode, Codeforces, software engineering]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/sparks-of-agi/3-coding.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 3 Coding (p. 21)"
  - id: s2
    resource: "/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 3.1.1 Coding challenges (part 1 of 2) (pp. 21–22)"
  - id: s3
    resource: "/papers/sparks-of-agi/1-2-organization-of-our-demonstration-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1.2 Organization of our demonstration (part 2 of 4) (pp. 9–10)"
  - id: s4
    resource: "/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 3.1.2 Real world scenarios (part 1 of 3) (pp. 22–24)"
  - id: s5
    resource: "/papers/sparks-of-agi/3-2-understanding-existing-code-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 3.2 Understanding existing code (part 1 of 3) (pp. 26–27)"
  - id: s6
    resource: "/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: C.1 Measuring human performance on LeetCode (part 1 of 4) (pp. 111–112)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md"
    title: "GPT-4 Technical Report: 3.2 Scaling of Capabilities on HumanEval (pp. 2–4)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-1.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 1 of 3) (pp. 4–6)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/a-6-codeforces-rating.md"
    title: "GPT-4 Technical Report: A.6 Codeforces rating (p. 25)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s11
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 4 of 6) (pp. 9–10)"
  - id: s12
    resource: "/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md"
    title: "A Survey of Large Language Models: 6.3.3 Further Discussion on CoT Prompting (pp. 53–54)"
  - id: s13
    resource: "/papers/llm-survey/4-1-1-data-source-part-2.md"
    title: "A Survey of Large Language Models: 4.1.1 Data Source (part 2 of 2) (p. 18)"
  - id: s14
    resource: "/papers/llm-survey/6-3-1-basic-cot-prompting-approach.md"
    title: "A Survey of Large Language Models: 6.3.1 Basic CoT Prompting Approach (p. 52)"
  - id: s15
    resource: "/papers/llm-survey/7-2-3-tool-manipulation.md"
    title: "A Survey of Large Language Models: 7.2.3 Tool Manipulation (pp. 62–63)"
  - id: s16
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s17
    resource: "/papers/helm/e-3-7-humaneval.md"
    title: "Holistic Evaluation of Language Models: E.3.7 HumanEval (p. 149)"
  - id: s18
    resource: "/papers/helm/e-3-8-apps.md"
    title: "Holistic Evaluation of Language Models: E.3.8 APPS (p. 149)"
---

# Code generation

## Summary

Coding is one of the clearest measures of LLM reasoning. [Sparks of AGI](/papers/sparks-of-agi/overview.md) finds early GPT-4 "able to code at a very high level", both writing code from instructions and understanding existing code ([3 Coding](/papers/sparks-of-agi/3-coding.md), p. 21). The [GPT-4 report](/papers/gpt-4-technical-report/overview.md) and [HELM](/papers/helm/overview.md) measure it with [HumanEval](/topics/humaneval.md). The [LLM survey](/papers/llm-survey/overview.md) links training on code ([Codex](/topics/codex.md)) to better reasoning in general.

## What the papers say

### Sparks of AGI
- **Scope:** coding challenges to real-world applications, assembly to high-level frameworks, data structures to games. GPT-4 can also simulate code execution and run pseudocode. It is "not perfect": it sometimes produces invalid or incorrect code, especially for long programs, but it improves from human feedback and compiler errors ([3 Coding](/papers/sparks-of-agi/3-coding.md), p. 21).
- **LeetCode (100 problems posted after the training cutoff), pass@1 / pass@5 overall:** GPT-4 38.0 / 53.0, text-davinci-003 19.0 / 36.0, Codex (code-davinci-002) 13.0 / 23.0. LeetCode users scored 38.2. By difficulty, GPT-4 got 68.2 easy, 40.0 medium and 10.7 hard at pass@1 (Table 2, [3.1.1 Coding challenges](/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md), p. 21).
- **Mock interviews:** GPT-4 solved all three rounds of LeetCode's interview assessment in 10 minutes of a 4.5-hour allotment, beating 93%, 97% and 100% of users ([1.2, part 2](/papers/sparks-of-agi/1-2-organization-of-our-demonstration-part-2.md), p. 9).
- Real-world tasks and code understanding are in [3.1.2](/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-1.md) and [3.2](/papers/sparks-of-agi/3-2-understanding-existing-code-part-1.md) (pp. 22–31). Human performance on LeetCode is in [C.1](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-1.md).

### GPT-4 Technical Report
- HumanEval 67.0% vs 48.1% for GPT-3.5 (Table 11, p. 32). The pass rate was forecast before training ([3.2](/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md)).
- **Competitive programming is still weak:** Codeforces rating 392 (below the 5th percentile). Leetcode easy 31/41, medium 21/80, hard 3/45 (Table 1, [4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-1.md), p. 5; [A.6 Codeforces rating](/papers/gpt-4-technical-report/a-6-codeforces-rating.md), p. 25).
- GPT-4 can introduce security vulnerabilities into code it writes ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), p. 10).

### A Survey of Large Language Models
- Codex (GPT fine-tuned on GitHub code, July 2021) "can solve very difficult programming problems" and also improves math problem solving ([2.2, part 4](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md), p. 9). Code data is thought to be the source of chain-of-thought reasoning ([6.3.3](/papers/llm-survey/6-3-3-further-discussion-on-cot-prompting.md), p. 53).
- Code is a specialized pre-training data source ([4.1.1](/papers/llm-survey/4-1-1-data-source-part-2.md), p. 18). Code is used as a CoT format and as a tool (compiler) ([6.3.1](/papers/llm-survey/6-3-1-basic-cot-prompting-approach.md), [7.2.3](/papers/llm-survey/7-2-3-tool-manipulation.md)).

### HELM
- Code models (especially code-davinci-002) beat text models on reasoning, even in natural language ([1.2, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8). HumanEval and APPS are targeted reasoning scenarios ([E.3.7](/papers/helm/e-3-7-humaneval.md), [E.3.8 APPS](/papers/helm/e-3-8-apps.md), p. 149).

## Related topics
- [HumanEval](/topics/humaneval.md) · [Codex](/topics/codex.md)
- [Mathematical reasoning](/topics/mathematical-reasoning.md) · [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md)
- [Tool use](/topics/tool-use.md)
